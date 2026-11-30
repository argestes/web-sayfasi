require "digest"

Jekyll::Hooks.register :site, :post_read do |site|
  source = File.join(site.source, "index.md")
  site.data["source_sha256"] = Digest::SHA256.file(source).hexdigest
end
