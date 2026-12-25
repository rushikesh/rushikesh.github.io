# frozen_string_literal: true
#
# Opens links to other websites in a new tab, in every post. Links within the site and #anchors are left alone.
# rel="noopener" stops the opened page from controlling the tab it came from.
module ExternalLinks
  SKIP = %r{<(script|style|pre|textarea)\b.*?</\1>|<!--.*?-->}mi
  LINK = /<a\s(?:"[^"]*"|'[^']*'|[^'">])*>/i
  HREF = %r{\shref\s*=\s*["']?\s*(?:https?:)?//([^/"'\s>?#:]+)}i

  def self.apply(html, own_host)
    html.gsub(Regexp.union(SKIP, LINK)) do |match|
      next match unless match.match?(/\A<a\s/i)

      host = match[HREF, 1]
      host && host.downcase.delete_prefix("www.") != own_host ? new_tab(match) : match
    end
  end

  def self.new_tab(tag)
    rel = tag[/\srel\s*=\s*["']([^"']*)["']/i, 1].to_s.split
    rel << "noopener" unless rel.include?("noopener")
    bare = tag.gsub(/\s(?:target|rel)\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+)/i, "")
    bare.sub(/\A<a/i) { |a| %(#{a} target="_blank" rel="#{rel.join(' ')}") }
  end
end

Jekyll::Hooks.register :posts, :post_convert do |post|
  own_host = post.site.config["url"].to_s[%r{//([^/:]+)}, 1].to_s.downcase.delete_prefix("www.")
  post.content = ExternalLinks.apply(post.content, own_host)
end
