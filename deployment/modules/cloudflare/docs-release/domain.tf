resource "cloudflare_pages_domain" "pixora_app_release_domain" {
  account_id   = var.cloudflare_account_id
  project_name = data.terraform_remote_state.cloudflare_account.outputs.pixora_app_archive_pages_project_name
  domain       = "docs.pixora.local"
}

resource "cloudflare_record" "pixora_app_release_domain" {
  name = "docs.pixora.local"
  proxied = true
  ttl = 1
  type = "CNAME"
  content = data.terraform_remote_state.cloudflare_pixora_app_docs.outputs.pixora_app_branch_pages_hostname
  zone_id = data.terraform_remote_state.cloudflare_account.outputs.pixora_app_zone_id
}
