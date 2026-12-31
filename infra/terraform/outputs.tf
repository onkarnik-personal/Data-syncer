output "static_ip" {
  type  = string
  value = aws_lightsail_static_ip.ip.ip_address
}