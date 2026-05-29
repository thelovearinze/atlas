terraform {
  required_providers {

    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {

  region = "us-east-1"
}

resource "aws_security_group" "atlas_sg" {

  name = "atlas-security-group"

  description = "Security group for Atlas EC2 instance"

  ingress {

    from_port = 22

    to_port = 22

    protocol = "tcp"

    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {

    from_port = 80

    to_port = 80

    protocol = "tcp"

    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {

    from_port = 0

    to_port = 0

    protocol = "-1"

    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_instance" "atlas_ec2" {

  ami = "ami-0c02fb55956c7d316"

  instance_type = "t2.micro"

  security_groups = [aws_security_group.atlas_sg.name]

  tags = {

    Name = "atlas-ec2"
  }
}