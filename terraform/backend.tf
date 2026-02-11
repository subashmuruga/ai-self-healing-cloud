terraform {
  backend "s3" {
    bucket         = "subash-ai-self-healing-tfstate"
    key            = "eks/terraform.tfstate"
    region         = "ap-south-1"
    encrypt        = true
  }
}
