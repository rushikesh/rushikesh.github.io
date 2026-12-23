# frozen_string_literal: true
#
# Recreates the WordPress listing URLs:
#   /page/2/   /category/tech/page/2/   /category/tech/java/   /tag/some-tag/
# plus summaries, the tag cloud, highlighting of imported code, and baseurl support.
require "cgi"
require "rouge"

Encoding.default_external = Encoding::UTF_8 # some tag URLs contain non-ASCII characters

module Archives
  def self.tag_slug(site, name)
    (site.data["tag_slugs"] || {})[name] || Jekyll::Utils.slugify(name) || name
  end

  class ListPage < Jekyll::PageWithoutAFile
    def initialize(site, dir, posts, num, total, data)
      super(site, site.source, num == 1 ? dir : File.join(dir, "page", num.to_s), "index.html")
      self.content = ""
      base = dir.empty? ? "/" : "/#{dir}/"
      @data = {
        "layout" => "list", "posts" => posts, "page_num" => num, "page_total" => total,
        "newer" => (num == 2 ? base : "#{base}page/#{num - 1}/" if num > 1),
        "older" => ("#{base}page/#{num + 1}/" if num < total),
      }.merge(data)
      @data["sitemap"] = false if num > 1
    end
  end

  class Generator < Jekyll::Generator
    safe true
    priority :high

    def generate(site)
      conf = site.config["archives"]
      posts = site.posts.docs.sort_by(&:date).reverse
      posts.each { |post| prepare(site, post) }

      paginate(site, "", posts, conf, {})

      parents = conf["category_parents"] || {}
      by_cat = Hash.new { |h, k| h[k] = [] }
      posts.each do |p|
        cats = p.data["categories"]
        (cats + cats.map { |c| parents[c] }).compact.uniq.each { |c| by_cat[c] << p }
      end
      by_cat.each do |cat, list|
        extra = { "title" => cat, "heading" => "Category: #{cat}" }
        extra["redirect_from"] = ["/category/#{cat}/"] if parents[cat]
        paginate(site, ["category", parents[cat], cat].compact.join("/"), list, conf, extra)
      end

      by_tag = Hash.new { |h, k| h[k] = [] }
      names = {}
      posts.each do |p|
        p.data["tags"].each do |t|
          slug = Archives.tag_slug(site, t)
          names[slug] ||= t
          by_tag[slug] << p unless by_tag[slug].last.equal?(p)
        end
      end
      by_tag.each do |slug, list|
        # Tags used once add nothing for search engines, so leave them out of the sitemap.
        extra = { "title" => names[slug], "heading" => "Tag: #{names[slug]}" }
        extra["sitemap"] = false if list.size < 2
        paginate(site, "tag/#{slug}", list, conf, extra)
      end

      # The portfolio used to live at the root: send its old URLs to the new folder.
      Dir.glob(File.join(site.source, "legacy-portfolio", "*.html")).sort.each do |file|
        name = File.basename(file)
        next if name == "index.html"

        page = Jekyll::PageWithoutAFile.new(site, site.source, "", name)
        page.content = ""
        page.data.merge!("permalink" => "/#{name}", "redirect_to" => "/legacy-portfolio/#{name}", "sitemap" => false)
        site.pages << page
      end

      # These appear on thousands of pages, so render each of them only once.
      site.config["tag_cloud"] = cloud(by_tag, names, conf["cloud_size"])
      site.config["sidebar_html"] = render(site, "sidebar.html", {})
      posts.each { |post| post.data["entry_html"] = render(site, "entry.html", "post" => post.to_liquid) }
    end

    private

    def render(site, include_name, vars)
      path = File.join(site.source, "_includes", include_name)
      payload = { "site" => site.site_payload["site"], "page" => {} }.merge(vars)
      site.liquid_renderer.file(path).parse(File.read(path))
          .render!(payload, registers: { site: site, page: {} }, strict_filters: true)
    end

    def paginate(site, dir, posts, conf, data)
      slices = posts.each_slice(conf["per_page"]).to_a
      slices.each_with_index do |slice, i|
        extra = i.zero? ? data : data.reject { |k, _| k == "redirect_from" }
        site.pages << ListPage.new(site, dir, slice, i + 1, slices.size, extra)
      end
    end

    def cloud(by_tag, names, size)
      top = by_tag.sort_by { |slug, l| [-l.size, slug] }.first(size)
      min, max = top.map { |_, l| l.size }.minmax
      top.sort_by { |slug, _| names[slug].downcase }.map do |slug, l|
        em = 0.8 + (1.1 * (l.size - min) / [max - min, 1].max)
        { "name" => names[slug], "url" => "/tag/#{slug}/", "count" => l.size, "size" => em.round(2) }
      end
    end

    def prepare(site, post)
      post.data["tag_links"] = post.data["tags"].map { |t| { "name" => t, "url" => "/tag/#{Archives.tag_slug(site, t)}/" } }
      text = post.content.gsub(%r{<(script|style|pre)\b.*?</\1>}m, " ")
      text = text.gsub(/```.*?```/m, " ").gsub(/^\#+\s.*$/, " ") if post.extname != ".html"
      words = CGI.unescapeHTML(text.gsub(/<[^>]+>/, " ")).split
      post.data["summary"] = CGI.escapeHTML(words.first(55).join(" ")) + (words.size > 55 ? " […]" : "")
      post.data["comments_list"] = (site.data["comments"] || {})[post.data["slug"]]
      return unless post.extname == ".html"

      post.content = Archives.with_baseurl(site, Archives.highlight(post.content))
    end
  end

  def self.highlight(html)
    html.gsub(%r{<pre><code class="language-([\w+#-]+)">(.*?)</code></pre>}m) do
      lang = Regexp.last_match(1)
      code = CGI.unescapeHTML(Regexp.last_match(2))
      lexer = Rouge::Lexer.find(lang) || Rouge::Lexers::PlainText
      out = Rouge::Formatters::HTML.new.format(lexer.new.lex(code))
      %(<div class="language-#{lang} highlighter-rouge"><div class="highlight"><pre class="highlight"><code>#{out}</code></pre></div></div>)
    end
  end

  # Imported posts use root-relative links (/slug/); prefix them when hosted in a sub-path.
  def self.with_baseurl(site, html)
    base = site.config["baseurl"].to_s.chomp("/")
    return html if base.empty?

    html.gsub(/<[a-zA-Z][^<>]*>/) { |tag| tag.gsub(%r{(\s(?:href|src)=["'])/(?!/)}, "\\1#{base}/") }
  end
end
