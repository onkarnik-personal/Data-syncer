import httpx
from sqlalchemy import select, delete
from ..schemas.schemas import ProductResponse, BatchMetadaSchema, SyncResponse
from sqlalchemy.ext.asyncio import AsyncSession
from ..models.models import Products,ProductTags,Images, Reviews, MetaData, BatchMetadata
from sqlalchemy.dialects.postgresql import insert
import random

DATA_URL = "https://dummyjson.com/products"

async def fetch_data(skip: int  = 0,  limit: int = 10):
    url = f"{DATA_URL}?skip={skip}&limit={limit}"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        response.raise_for_status()
        return ProductResponse.model_validate(response.json())

async def post_data(session: AsyncSession, count: int):
    start = 0
    size = 20
    synced_count = 0
    successful_batches = 0
    failed_batches = 0
    errors = []

    if count == 0:
        return SyncResponse(
            requested_count=0,
            synced_count=0,
            successful_batches=0,
            failed_batches=0,
            errors=[],
        )

    while True:
        if count - start < size:
            size = count-start

        response = await fetch_data(skip=start, limit=size)

        if not response.products:
            break

        batch_metadata = BatchMetadaSchema(
            success = True,
            start = start,
            size = size,
            count = count,
        )
        try:
            async with session.begin():
                await sync_products_db(session, response)
            synced_count += len(response.products)
            successful_batches += 1
        except Exception as exc:
            batch_metadata.success = False
            batch_metadata.error = str(exc)
            failed_batches += 1
            errors.append(f"Batch starting at {start} failed: {exc}")
        finally:
            async with session.begin():
                log_res = await log_batch_resuslts(session, batch_metadata=batch_metadata)
                out_res = batch_metadata.model_dump()
                out_res["id"] = log_res
                print(f"Batch logged: {out_res}")

        start += size
        if start >= count:
            break

    return SyncResponse(
        requested_count=count,
        synced_count=synced_count,
        successful_batches=successful_batches,
        failed_batches=failed_batches,
        errors=errors,
    )


async def log_batch_resuslts(session: AsyncSession , batch_metadata: BatchMetadaSchema):
    insert_stmt = insert(BatchMetadata).values(batch_metadata.model_dump()).returning(BatchMetadata.id)
    response = await session.execute(insert_stmt)
    return response.scalar_one()

async def sync_products_db(session: AsyncSession, data: ProductResponse):    
    if not data.products:
        return {
            "message": "API returnted No products to sync",
            "product": [],
            "reviews": [],
            "tags": [],
            "images": [],
            "metadat": []
        }

    # if random.random() < 0.3:
    #     raise RuntimeError("simulated batch failure")

    products = data.products
    product_rows = []
    tag_rows = []
    review_rows = []
    meta_rows = []
    images_row = []

    for product in products:
        product_row = product.model_dump(
            exclude={"id", "dimensions", "tags", "reviews", "meta", "images"}
        )
        product_row["platform_id"] = product.id
        product_row.update(product.dimensions.model_dump())
        product_rows.append(product_row)

        for tag in product.tags:
            tag_row = {
                "product_id": product.id,
                "tag_name": tag
            }
            tag_rows.append(tag_row)
        
        if product.reviews:
            for review in product.reviews:
                review_row = review.model_dump()
                review_row["product_id"] = product.id
                review_rows.append(review_row)

        if product.meta:
            meta_row = product.meta.model_dump()
            meta_row["product_id"] = product.id
            meta_rows.append(meta_row)

        for image in product.images:
            image_row = {
                "product_id" : product.id,
                "url": image
            }
            images_row.append(image_row)


    insert_product_stmt = insert(Products).values(product_rows)
    update_product_stmt = insert_product_stmt.on_conflict_do_update(
        index_elements=[Products.platform_id],
        set_= {
            key: insert_product_stmt.excluded[key]
            for key in product_rows[0]
            if key!= "platform_id"
        }
    )
    product_ids = [product.id for product in products]
    delete_reviews_stmt = delete(Reviews).where(Reviews.product_id.in_(product_ids))
    insert_reviews_stmt = insert(Reviews).values(review_rows)

    delete_images_stmt = delete(Images).where(Images.product_id.in_(product_ids))
    insert_images_stmt = insert(Images).values(images_row)

    delete_tags_stmt = delete(ProductTags).where(ProductTags.product_id.in_(product_ids))
    insert_tags_stmt = insert(ProductTags).values(tag_rows)

    insert_meta_stmt = insert(MetaData).values(meta_rows)
    update_meta_stmt = insert_meta_stmt.on_conflict_do_update(
        index_elements=[MetaData.product_id],
        set_= {
            key: insert_meta_stmt.excluded[key]
            for key in meta_rows[0]
        }
    )

    await session.execute(update_product_stmt)

    await session.execute(delete_images_stmt)
    await session.execute(insert_images_stmt)

    await session.execute(delete_reviews_stmt)
    await session.execute(insert_reviews_stmt)

    await session.execute(delete_tags_stmt)
    await session.execute(insert_tags_stmt)

    await session.execute(update_meta_stmt)

    get_product_stmt = select(Products).where(Products.platform_id.in_([p.id for p in products]))
    get_reviews_stmt = select(Reviews).where(Reviews.product_id.in_([p.id for p in products]))
    get_tags_stmt = select(ProductTags).where(ProductTags.product_id.in_([p.id for p in products]))
    get_images_stmt = select(Images).where(Images.product_id.in_([p.id for p in products]))
    get_metadata_stmt = select(MetaData).where(MetaData.product_id.in_([p.id for p in products]))


    product_res = await session.scalars(get_product_stmt)
    review_res = await session.scalars(get_reviews_stmt)
    tags_res = await session.scalars(get_tags_stmt)
    images_res = await session.scalars(get_images_stmt)
    metadata_res = await session.scalars(get_metadata_stmt)

    

    return {
        "message": f"Products sync is done for {len(product_res.all())} products",
        "product": product_res.all(),
        "reviews": review_res.all(),
        "tags": tags_res.all(),
        "images": images_res.all(),
        "metadat": metadata_res.all()
    }
