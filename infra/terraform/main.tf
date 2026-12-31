provider "aws" {
  region = "ap-south-1"
}

resource "aws_lightsail_instance" "app" {
  name              = "data-syncer-vm"
  availability_zone = "ap-south-1a"
  bundle_id         = var.bundle_id
  blueprint_id      = "amazon_linux_2023"

  key_pair_name = aws_lightsail_key_pair.ssh.name

  tags = {
    "project_name" = var.project_name
  }
}

resource "aws_lightsail_key_pair" "ssh" {
  name       = "data-syncer-ssh"
  public_key = file(var.ssh_file_path)
}

resource "aws_lightsail_static_ip" "ip" {
  name = "data-syncer-ip"
}

resource "aws_lightsail_static_ip_attachment" "ip_attachment" {
  static_ip_name = aws_lightsail_static_ip.ip.name
  instance_name  = aws_lightsail_instance.app.name
}

resource "aws_lightsail_instance_public_ports" "firewall" {
  instance_name = aws_lightsail_instance.app.name

  port_info {
    protocol   = "tcp"
    from_port  = 22
    to_port    = 22
    cidrs      = [var.my_ip]
    ipv6_cidrs = [var.my_ip_ipv6]
  }

  port_info {
    protocol   = "tcp"
    from_port  = 80
    to_port    = 80
    cidrs      = ["0.0.0.0/0"]
    ipv6_cidrs = ["::/0"]
  }

  port_info {
    protocol   = "tcp"
    from_port  = 443
    to_port    = 443
    cidrs      = ["0.0.0.0/0"]
    ipv6_cidrs = ["::/0"]
  }
}