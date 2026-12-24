import datetime as dt
import json
import re
import shutil
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from helpers import NOW, REPO, bs, build, jsonld, make_site, post_text


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name == "href" and value and value.startswith("/") and not value.startswith("//"):
                self.hrefs.add(value)


class Markdown(unittest.TestCase):
    def test_inline_and_escape(self):
        out = bs.markdown("Hello **bold** and *it* and `a<b` and <script>x</script> [l](https://a.b/?x=1&y=2)", ".")
        self.assertIn("<strong>bold</strong>", out)
        self.assertIn("<em>it</em>", out)
        self.assertIn("<code>a&lt;b</code>", out)
        self.assertNotIn("<script>", out)
        self.assertIn('href="https://a.b/?x=1&amp;y=2" rel="noopener"', out)

    def test_blocks(self):
        md = "## H\n\n- a\n- b\n\n1. x\n2. y\n\n> quote\n\n| A | B |\n|---|---|\n| 1 | 2 |\n\n```\ncode <b>\n```\n"
        out = bs.markdown(md, ".")
        for frag in ("<h2>H</h2>", "<ul><li>a</li><li>b</li></ul>", "<ol><li>x</li><li>y</li></ol>", "<blockquote>", "<table>",
                     "<th>A</th>", "<td>2</td>", "<pre><code>code &lt;b&gt;"):
            self.assertIn(frag, out)
        self.assertIn('class="table-wrap"', out)

    def test_image_with_caption_and_size(self):
        out = bs.markdown("![alt text](/assets/posts/img/art-compare.jpg)\n*A caption*", str(REPO))
        self.assertIn("<figure><img", out)
        self.assertIn("<figcaption>A caption</figcaption>", out)
        self.assertRegex(out, r'width="\d+" height="\d+"')


class Loading(unittest.TestCase):
    def setUp(self):
        self.root = make_site()
        self.addCleanup(shutil.rmtree, self.root, True)

    def test_ok(self):
        posts, errs = bs.load_posts(self.root, NOW)
        self.assertEqual(errs, [])
        self.assertEqual([p["slug"] for p in posts], ["beta-post", "alpha-post"])  # newest first

    def test_future_time_refused(self):
        f = self.root / "content/journal/beta-post/en.md"
        f.write_text(f.read_text().replace("2026-11-02T19:00", "2026-11-03T20:01"))
        _, errs = bs.load_posts(self.root, NOW)
        self.assertTrue(any("future" in e for e in errs), errs)

    def test_requires_both_originals_and_matching_names(self):
        (self.root / "content/journal/beta-post/ko.md").unlink()
        _, errs = bs.load_posts(self.root, NOW)
        self.assertTrue(any("ko original missing" in e for e in errs))
        f = self.root / "content/journal/alpha-post/en.md"
        f.write_text(f.read_text().replace("slug: alpha-post", "slug: other"))
        _, errs = bs.load_posts(self.root, NOW)
        self.assertTrue(any("slug" in e for e in errs))

    def test_bad_time_format_and_forbidden_text(self):
        f = self.root / "content/journal/alpha-post/en.md"
        f.write_text(f.read_text().replace("2026-11-01T19:00+09:00", "2026-11-01"))
        _, errs = bs.load_posts(self.root, NOW)
        self.assertTrue(any("published must look like" in e for e in errs))
        g = self.root / "content/journal/beta-post/ko.md"
        g.write_text(g.read_text() + "\nsee /Users/someone/secret\n")
        _, errs = bs.load_posts(self.root, NOW)
        self.assertTrue(any("forbidden" in e for e in errs))

    def test_translation_needs_translation_of(self):
        d = self.root / "content/journal/alpha-post"
        (d / "ja.md").write_text(post_text("alpha-post", "ja", "T", "2026-11-01T19:00+09:00").replace("translation_of: en\n", ""))
        _, errs = bs.load_posts(self.root, NOW)
        self.assertTrue(any("translation_of" in e for e in errs))

    def test_queue_must_not_carry_published(self):
        root = make_site(queue=("gamma-post",))
        self.addCleanup(shutil.rmtree, root, True)
        self.assertEqual(bs.queue_errors(root), [])
        f = root / "content/queue/01-gamma-post/en.md"
        f.write_text(f.read_text().replace("category: making-of", "category: making-of\npublished: 2026-11-03T19:00+09:00"))
        self.assertTrue(any("must not carry" in e for e in bs.queue_errors(root)))


class Output(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = make_site()
        cls.ctx = build(cls.root)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.root, True)

    def read(self, rel):
        return (self.root / rel).read_text(encoding="utf-8")

    def test_files_exist(self):
        for rel in ("index.html", "ko/index.html", "about/index.html", "ko/about/index.html", "privacy/index.html", "journal/index.html",
                    "ko/journal/index.html", "journal/alpha-post/index.html", "ko/journal/beta-post/index.html", "journal/feed.xml",
                    "ko/journal/feed.xml", "sitemap.xml", "robots.txt", "llms.txt", "404.html"):
            self.assertTrue((self.root / rel).is_file(), rel)

    def test_footer_links_shared_terms_not_own_page(self):
        ko = "https://ipe.rest/ko/legal/terms/"
        en = "https://ipe.rest/en/legal/terms/"
        self.assertEqual(bs.terms_url("ko"), ko)
        for lang in bs.LANGS:
            if lang != "ko":
                self.assertEqual(bs.terms_url(lang), en, lang)
        for rel, want, label in (("index.html", en, "Terms of Use"), ("journal/alpha-post/index.html", en, "Terms of Use"),
                                 ("ko/index.html", ko, "이용약관"), ("ko/journal/index.html", ko, "이용약관")):
            foot = self.read(rel).split('<footer class="site-footer">', 1)[1]
            self.assertIn('<a href="%s">%s</a>' % (want, label), foot, rel)
            self.assertIn('/privacy/">', foot, rel)
        # no own terms page, sitemap entry or link to one
        self.assertFalse((self.root / "terms").exists())
        self.assertFalse((self.root / "ko/terms").exists())
        for rel in ("sitemap.xml", "llms.txt", "index.html", "ko/index.html", "404.html"):
            self.assertNotIn("inkisle.ipe.rest/terms/", self.read(rel), rel)
            self.assertNotIn('href="/terms/', self.read(rel), rel)
            self.assertNotIn('href="/ko/terms/', self.read(rel), rel)

    def test_head_seo(self):
        h = self.read("journal/alpha-post/index.html")
        self.assertIn('<link rel="canonical" href="https://inkisle.ipe.rest/journal/alpha-post/">', h)
        self.assertIn('hreflang="ko" href="https://inkisle.ipe.rest/ko/journal/alpha-post/"', h)
        self.assertIn('hreflang="x-default" href="https://inkisle.ipe.rest/journal/alpha-post/"', h)
        self.assertIn('<html lang="en" dir="ltr"', h)
        self.assertIn('property="og:image" content="https://inkisle.ipe.rest/assets/og-image.png"', h)
        self.assertIn("2026-11-01T19:00:00+09:00", h)
        self.assertIn("/assets/inkisle.css?v=" + bs.ASSET_V, h)

    def test_json_ld(self):
        post = jsonld(self.read("journal/alpha-post/index.html"))[0]["@graph"]
        types = {n["@type"] for n in post}
        self.assertTrue({"WebSite", "BlogPosting", "BreadcrumbList", "Organization"} <= types)
        bp = next(n for n in post if n["@type"] == "BlogPosting")
        self.assertEqual(bp["datePublished"], "2026-11-01T19:00:00+09:00")
        self.assertEqual(bp["inLanguage"], "en")
        self.assertEqual(bp["author"]["@id"], bs.ORG_ID)
        crumbs = next(n for n in post if n["@type"] == "BreadcrumbList")["itemListElement"]
        self.assertEqual([c["position"] for c in crumbs], [1, 2, 3])
        home = jsonld(self.read("index.html"))[0]["@graph"]
        g = next(n for n in home if n["@type"] == "VideoGame")
        self.assertEqual(g["name"], "Inkisle")
        self.assertNotIn("offers", g)
        self.assertNotIn("datePublished", g)
        self.assertIn("Blog", {n["@type"] for n in jsonld(self.read("journal/index.html"))[0]["@graph"]})

    def test_ipe_rest_links_header_and_footer(self):
        h = self.read("index.html")
        self.assertGreaterEqual(h.count('href="https://ipe.rest/"'), 2)
        self.assertLess(h.index("ipe-link"), h.index("<main"))
        self.assertGreater(h.rindex('href="https://ipe.rest/"'), h.index("</main>"))

    def test_status_is_honest(self):
        h = self.read("index.html").lower()
        self.assertIn("not yet released", h)
        self.assertNotIn("app store", h)
        self.assertNotIn("download", h)

    def test_sitemap_robots_llms_feed(self):
        sm = self.read("sitemap.xml")
        self.assertIn("<loc>https://inkisle.ipe.rest/journal/beta-post/</loc>", sm)
        self.assertIn("<lastmod>2026-11-02</lastmod>", sm)
        self.assertIn("Sitemap: https://inkisle.ipe.rest/sitemap.xml", self.read("robots.txt"))
        self.assertIn("GPTBot", self.read("robots.txt"))
        llms = self.read("llms.txt")
        self.assertIn("NOT been released", llms)
        self.assertIn("https://inkisle.ipe.rest/journal/alpha-post/", llms)
        feed = self.read("journal/feed.xml")
        self.assertIn("<pubDate>Mon, 02 Nov 2026 19:00:00 +0900</pubDate>", feed)
        self.assertLess(feed.index("beta-post"), feed.index("alpha-post"))

    def test_404_noindex_and_no_external_assets(self):
        self.assertIn("noindex", self.read("404.html"))
        for rel in ("index.html", "journal/alpha-post/index.html"):
            h = self.read(rel)
            self.assertNotRegex(h, r'<script[^>]+src="https?://')
            self.assertNotRegex(h, r'<link[^>]+rel="stylesheet"[^>]+href="https?://')

    def test_retired_releases_stub_redirects_home_and_stays_unlisted(self):
        for l in self.ctx.langs:
            home = bs.path_home(l)
            h = self.read(("" if l == "en" else l + "/") + "releases/index.html")
            self.assertIn('<meta name="robots" content="noindex,follow">', h)
            self.assertIn('<meta http-equiv="refresh" content="0; url=%s">' % home, h)
            self.assertIn('location.replace("%s")' % home, h)
            self.assertIn('<a href="%s">' % home, h)
            self.assertIn('<html lang="%s">' % l, h)
        for rel in ("sitemap.xml", "llms.txt", "index.html", "ko/index.html", "about/index.html", "journal/index.html"):
            self.assertNotIn("/releases/", self.read(rel), rel)

    def test_deterministic(self):
        a = bs.build_all(self.ctx)
        b = bs.build_all(bs.make_ctx(self.root, NOW)[0])
        self.assertEqual(a, b)

    def test_lang_switcher_and_pagination(self):
        h = self.read("ko/journal/alpha-post/index.html")
        self.assertIn('lang="en"', h)
        self.assertIn('aria-current="page"', h)
        self.assertIn('<option value="/journal/alpha-post/" lang="en">English</option>', h)
        self.assertIn('<html lang="ko"', h)

    def test_pagination_with_many_posts(self):
        posts = tuple(("post-%02d" % i, "2026-10-%02dT19:00+09:00" % (i + 1)) for i in range(12))
        root = make_site(posts=posts)
        self.addCleanup(shutil.rmtree, root, True)
        build(root)
        self.assertTrue((root / "journal/page/2/index.html").is_file())
        self.assertIn('rel="next"', (root / "journal/index.html").read_text())
        self.assertIn("https://inkisle.ipe.rest/journal/page/2/", (root / "sitemap.xml").read_text())
        # the language picker on page 2 offers page 2 of both languages, not only the page's own language
        for pg in ("journal/page/2/index.html", "ko/journal/page/2/index.html"):
            picker = re.search(r'<select class="ipe-lang__select".*?</select>', (root / pg).read_text(), re.S).group(0)
            self.assertEqual(re.findall(r'<option value="([^"]*)"', picker), ["/journal/page/2/", "/ko/journal/page/2/"], pg)


class RealRepo(unittest.TestCase):
    """The committed sources themselves."""

    def test_sources_valid(self):
        ctx, errs = bs.make_ctx(REPO)
        self.assertEqual(errs, [])

    def test_i18n_keys_and_placeholders(self):
        base = json.loads((REPO / "content/i18n/en.json").read_text())
        self.assertEqual(set(base), set(bs.KEYS))
        for f in sorted((REPO / "content/i18n").glob("*.json")):
            d = json.loads(f.read_text())
            self.assertEqual(set(d), set(bs.KEYS), f.name)
            for k in ("hero_h1", "journal_title", "nav_home"):
                self.assertTrue(d[k].strip(), (f.name, k))

    def test_pages_keep_placeholders_and_links(self):
        for lang in bs.LANGS:
            for slug in ("about", "privacy"):
                f = REPO / "content/pages" / lang / (slug + ".md")
                if not f.exists():
                    continue
                t = f.read_text(encoding="utf-8")
                self.assertIn("{{EMAIL}}", t, f)
                if slug == "privacy":
                    self.assertIn("{{EFFECTIVE}}", t, f)
                    self.assertIn("{{OPERATOR}}", t, f)
                self.assertNotIn("@gmail", t, f)  # the address is a placeholder, never hard-coded in a translation

    def test_no_own_terms_page_only_shared_link(self):
        self.assertEqual(sorted(REPO.glob("content/pages/*/terms.md")), [])
        self.assertFalse((REPO / "terms").exists())
        for lang in bs.LANGS:
            pre = "" if lang == "en" else lang + "/"
            self.assertFalse((REPO / pre / "terms").exists(), lang)
            foot = (REPO / pre / "index.html").read_text(encoding="utf-8").split('<footer class="site-footer">', 1)[1]
            self.assertIn('<a href="%s">' % bs.terms_url(lang), foot, lang)
        for f in list((REPO / "content").rglob("*.md")):
            self.assertIsNone(re.search(r"\]\((?:/[a-zA-Z-]+)?/terms/|inkisle\.ipe\.rest(?:/[a-zA-Z-]+)?/terms/", f.read_text(encoding="utf-8")), f)
        sm = (REPO / "sitemap.xml").read_text(encoding="utf-8")
        self.assertNotIn("/terms/", sm)

    def test_asset_references_exist(self):
        for f in list((REPO / "content").rglob("*.md")):
            for m in re.finditer(r"\]\((/assets/[^)\s]+)\)", f.read_text(encoding="utf-8")):
                self.assertTrue((REPO / m.group(1).lstrip("/")).is_file(), "%s -> %s" % (f.name, m.group(1)))
        for slug in {p.name.split("-", 1)[1] for p in (REPO / "content/queue").glob("*")} | {p.name for p in (REPO / "content/journal").glob("*")}:
            self.assertTrue((REPO / "assets/posts" / (slug + ".svg")).is_file(), slug)

    def test_static_assets(self):
        for rel in ("assets/inkisle.css", "assets/inkisle.js", "assets/logo.svg", "assets/favicon.svg", "assets/hero.svg", "assets/icon-180.png",
                    "assets/og-image.png", "CNAME"):
            self.assertTrue((REPO / rel).is_file(), rel)
        self.assertEqual(bs.img_size(REPO, "/assets/og-image.png"), (1200, 630))
        self.assertEqual((REPO / "CNAME").read_text().strip(), "inkisle.ipe.rest")

    def test_asset_version_in_pages_matches(self):
        self.assertTrue(bs.ASSET_V)

    def test_generated_html_internal_links_exist(self):
        marker = "<!-- %s -->" % bs.GEN_MARK
        broken = []
        for page in sorted(REPO.rglob("*.html")):
            html = page.read_text(encoding="utf-8")
            if marker not in html:
                continue
            parser = LinkParser()
            parser.feed(html)
            parser.close()
            for href in sorted(parser.hrefs):
                path = unquote(urlsplit(href).path)
                target = REPO / path.lstrip("/")
                candidates = [target / "index.html"]
                if not path.endswith("/"):
                    candidates.append(target)
                if not any(f.is_file() and REPO in f.resolve().parents for f in candidates):
                    broken.append(f"{page.relative_to(REPO)} -> {href}")
        self.assertFalse(broken, "Broken internal links:\n" + "\n".join(broken))

    def test_indexnow_key_file(self):
        keys = [p for p in REPO.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}\.txt", p.name)]
        self.assertEqual(len(keys), 1)
        self.assertEqual(keys[0].read_text().strip(), keys[0].stem)


    def test_built_site_lists_the_twelve_languages(self):
        home = (REPO / "index.html").read_text(encoding="utf-8")
        langs = re.findall(r'<option value="[^"]*" lang="([\w-]+)"', home)
        self.assertEqual(langs, ["en", "ko", "ja", "zh-Hant", "es", "pt-BR", "fr", "de", "id", "th", "vi", "tr"])

    def test_seo_stays_intact_and_no_language_list_in_footer(self):
        root = make_site()
        self.addCleanup(shutil.rmtree, root, True)
        build(root)
        h = (root / "index.html").read_text(encoding="utf-8")
        self.assertIn('<link rel="canonical" href="https://inkisle.ipe.rest/">', h)
        self.assertIn('hreflang="x-default" href="https://inkisle.ipe.rest/"', h)
        self.assertNotIn("http-equiv", h)  # no meta refresh
        foot = h.split("</main>")[1]
        self.assertNotIn("foot-langs", foot)
        self.assertIn('<option value="/ko/" lang="ko">', h)
        self.assertNotIn("<details", h)


if __name__ == "__main__":
    unittest.main()
