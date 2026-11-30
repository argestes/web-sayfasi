require "jekyll"
require "yaml"
require "tmpdir"
require "fileutils"

input, output, assets, title_override, lang_override = ARGV
source = File.read(input, encoding: "UTF-8").delete_prefix("\uFEFF")
raise "Input must be valid UTF-8" unless source.valid_encoding?
metadata = {}
if (match = source.match(/\A---\r?\n(.*?)\r?\n(?:---|\.\.\.)[ \t]*\r?\n/m))
  metadata = YAML.safe_load(match[1], permitted_classes: [Date, Time], aliases: false) || {}
  raise "Front matter must be a mapping" unless metadata.is_a?(Hash)
  source = source[match[0].length..]
end
title = title_override.empty? ? metadata.fetch("title", File.basename(input, ".md")) : title_override
lang = lang_override.empty? ? metadata.fetch("lang", "tr") : lang_override
raise "Title and language must be text" unless title.is_a?(String) && lang.is_a?(String)
Dir.mktmpdir("markdown-to-pdf-jekyll-") do |work|
  FileUtils.mkdir_p(File.join(work, "_layouts"))
  FileUtils.cp(File.join(assets, "document.html"), File.join(work, "_layouts", "document.html"))
  front_matter = { "layout" => "document", "title" => title, "lang" => lang, "render_with_liquid" => false }
  File.write(File.join(work, "index.md"), front_matter.to_yaml + "---\n" + source)
  config = Jekyll.configuration({
    "source" => work, "destination" => File.join(work, "_site"),
    "config" => [], "safe" => true, "quiet" => true,
    "plugins" => [], "markdown" => "kramdown", "highlighter" => "rouge",
    "kramdown" => { "input" => "GFM", "hard_wrap" => false },
    "document_css" => File.read(File.join(assets, "document.css")),
    "cache_dir" => File.join(work, ".jekyll-cache")
  })
  Jekyll::Site.new(config).process
  FileUtils.cp(File.join(work, "_site", "index.html"), output)
end
