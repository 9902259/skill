# Fetching magazine covers and J-pop album covers

Goal: get a cover picture large enough to study (type, colours, poses), and be sure which issue or album it belongs to. For product photos use `image-recovery.md` instead.

The addresses and sizes below come from real fetching on 2026-12-25 (magazines) and 2026-12-26 (albums). Sites change, so look at the first result before you fetch a batch.

## Before you fetch

1. Look in the project's own image store first. In the magazine project that is the `assets/copyrighted` branch of its private repository, with its index and `SOURCES.md`.
2. After you fetch, save the picture there with its source address, owner, and date, so nobody has to look for it again. Never commit a cover to this public repository; only links go here.

## Magazine covers

Start with the publisher's own list of issues. If there is none, use Fujisan to see which issues exist, then get a larger copy by ISBN or from the press release.

| Source | How | Size obtained |
| - | - | - |
| LARME, publisher | Read the image addresses on https://larme.co/magazine/ (26 issues, 046–071). Remove the size ending: `048-498x640.jpg` becomes `048.jpg`. | 1129–2977 px wide (8 issues) |
| Rakuten Books, by ISBN | `https://thumbnail.image.rakuten.co.jp/@0_mall/book/cabinet/<last 4 digits of ISBN>/<ISBN>_1_2.jpg`, for example [9784396880286](https://thumbnail.image.rakuten.co.jp/@0_mall/book/cabinet/0286/9784396880286_1_2.jpg) | 781–937 px wide (14 of 14 Zipper ISBNs) |
| PR TIMES press release | For an issue that is not on sale yet, search the issue title plus プレスリリース. The cover addresses are in the page source, with the original size in the file name; `?width=1000&format=jpeg` sets the size. Example: [Zipper 2026–27 winter](https://prtimes.com/main/html/rd/p/000002095.000004237.html) | 1000 × 1414 px |
| Fujisan, back issues | `https://www.fujisan.co.jp/product/<title id>/b/list/`, older issues at `?page=2`. Each picture is `https://img.fujisan.co.jp/images/products/backnumbers/<issue id>_n.jpg`; change `_n` to `_l`. | About 353–391 × 500 px |
| Neowing, single product | The `og:image` of the product page. Example: [Popteen 2022-06, no-gift edition](https://www.neowing.co.jp/product/NEOBK-2732217) | 366 × 500 px |

Fujisan title ids: [LARME](https://www.fujisan.co.jp/product/1281695261/b/list/) 1281695261, [sweet](https://www.fujisan.co.jp/product/1281680043/b/list/) 1281680043, [ViVi](https://www.fujisan.co.jp/product/2220/b/list/) 2220, [Zipper](https://www.fujisan.co.jp/product/1313/b/list/) 1313, [bis](https://www.fujisan.co.jp/product/1281701631/b/list/) 1281701631, [Popteen](https://www.fujisan.co.jp/product/2473/b/list/) 2473. Find another title's id with a web search for the magazine name plus "fujisan バックナンバー"; a guessed Fujisan search address returned 404.

### Match the cover to its issue

- Fujisan: the picture's `alt` text gives title, issue, and sale date, and `<issue id>` is also the issue's page, `/product/<title id>/b/<issue id>/`.
- LARME: most file names are the issue number, but some are not (067 is `S__295477253.jpg`). Read the number from the list entry or the cover itself.
- Rakuten: you build the address from the ISBN, so open the picture and check the title and issue on it.
- One issue can have several covers, each with its own ISBN or product page. Zipper autumn 2025 has three (ISBN ending 0262, 0279, 0286), and the no-gift edition of Popteen 2022-06 has a different model from the regular one. Record the edition, not only the issue.

### When a cover is missing

1. Notice it. Fujisan sends a "NO IMAGE" picture with a normal 200 answer. Of 59 pictures checked, the 4 placeholders were all 300 × 409 px and the real covers were all 500 px high.
2. Identify the issue and edition. The placeholder itself says neither: read them from the `alt` text or the issue page on Fujisan. If you have only the picture, ask for the address it came from.
3. Find the ISBN on a publisher or bookseller page. Search the title, issue, and edition; Rakuten Books shows the ISBN in its page title ([example](https://books.rakuten.co.jp/rb/18340567/)).
4. Check the ISBN with openBD, which needs an ISBN to start from and cannot search by title: `https://api.openbd.jp/v1/get?isbn=<isbn>,<isbn>`, up to 1,000 at once ([specification, page 10](https://openbd.jp/pdf/api20170123.pdf#page=10)). It names the issue and often the cover person, which tells editions apart. For Zipper its `cover` field was empty and the spring 2026 issue had no record, so use it for names, not pictures.
5. Try the Rakuten address with that ISBN, ending `_1_2`, then `_1_3` and `_1_4`. The higher numbers are sometimes the same picture and sometimes another cover: for 9784396880293 the group cover was `_1_4`. No ending at all gave 404.
6. This works for magazines sold as books (mook, ISBN 978…). For a magazine with only a 4910… barcode, Popteen 2022-06, every ending gave 404.
7. If it is still missing, say which edition you found and which you did not.

Did not work on 2026-12-25: maruzenjunkudo.co.jp refused (403), and zipper.jp closed the connection.

## J-pop album and single covers

Use Apple's public catalogue, the iTunes Search API ([documentation](https://performance-partners.apple.com/search-api)). No key is needed.

1. Search by artist: `https://itunes.apple.com/search?term=<artist>&country=jp&entity=album&limit=10&lang=ja_jp`.
2. Take `artworkUrl100` and change `100x100bb` to `600x600bb`. About 140 covers came back at 600 × 600 this way. Apple documents only the 60 and 100 px sizes ([field list](https://developer.apple.com/library/content/documentation/AudioVideo/Conceptual/iTuneSearchAPI/UnderstandingSearchResults.html)), so the larger one may stop working.
3. Keep `artistName`, `collectionName`, `releaseDate`, and `collectionId` from the same record as the picture. The page to cite is `https://music.apple.com/jp/album/<collectionId>`.
4. Open every picture and describe only what you see. One download was cut short, so also check that the file opens.

### Match the cover to its release

- The catalogue may show an English or romanised title even with `lang=ja_jp`, and singles list each edition separately (通常盤 is the regular one). Keep the edition in your notes.
- An artist may be filed under an earlier or later group name. Search each name.
- `releaseDate` is the catalogue's date. Compare it with another source, such as the Billboard JAPAN product page ([example](https://www.billboard-japan.com/goods/detail/52992)).

### Limits

- Apple allows about 20 calls a minute ([documentation](https://performance-partners.apple.com/search-api)). Go slower than that: at roughly 9 to 13 searches a minute, plus the picture downloads, some searches were refused with 403.
- At a 403, stop that batch and note the artist as not seen. Six refused artists were answered in a smaller batch a minute or two later; BiSH, MALICE MIZER, ナナヲアカリ, and ゆるめるモ! were not, so their covers are still unseen. That the 403 means "too fast" is an inference from this pattern and from [developer reports](https://developer.apple.com/forums/thread/66399); Apple does not say so.
- Vocaloid covers were not searched one by one. Most are illustrations.
