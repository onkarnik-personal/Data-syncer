variable "project_name" {
  description = "Project name to group resources"
  type        = string
  default     = "data_syncer"

}

variable "bundle_id" {
  description = "Type of lightsail container"
  type        = string
  default     = "micro_3_1"
}

variable "environment" {
  description = "App environment"
  type        = string
  default     = "dev"
}

variable "my_ip" {
  description = "Ip of my home PC with /32"
  type        = string
}