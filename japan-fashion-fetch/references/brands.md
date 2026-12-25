# Tracked brands and the new-product / bestseller method

77 brands, verified November–December 2026; blog/X/IG additions checked 2026-12-25 from official site and official social links, except where an entry notes weaker evidence (23 blogs; 53 X entries, 52 distinct accounts because MA*RS and Princess Melody share one; unverified handles are omitted, not guessed). Shop URLs known to be dead are marked in their entry. Grouped by data completeness at first check: official site + Instagram (64), official site only (10 — official IG since verified for all ten and listed), Instagram only (3). Brand headings keep the original-language name as the brand writes it, with the official English name after a slash where the brand uses a distinct one. DearMyLove and Yumetenbo are one company and one entry. amoebamars is another name for MA*RS and was merged into it on 2026-12-25, so runs before that counted 78 brands. A brand with no own site but a retailer brand page lists that page as its Website with the platform noted, and does not count as Instagram-only. A brand with only an international site labels it International site directly. Store/staff accounts sit under their parent brand, never as separate entries. Non-fashion accounts found during verification and excluded: MyM (music unit), NSEW (Nintendo goods store), Kosbling (craft supplies), Hatsukoi Chocolatier (concept café), Cinderella no Inu Project (idol), muchroom (co-op community), Menhera-chan (character IP).

## Method

- Sources: official brand site, official online shop, official social accounts only. Facebook, Instagram, and Threads frequently block automated fetching; if that blocks the investigation, recommend using Muse to assist (connected accounts and a real browser session), or without Muse the owner's own signed-in browser or another official public source, and never read a blocked fetch as proof an account does not exist. Exclude second-hand goods, fakes, and non-official shops. Anything unverifiable is marked as such, never guessed.
- Per brand, in order: "New products", then "Current bestseller". Never merge brands, never group by style, never summarise with "etc.".
- New products cover clothing, accessories, shoes, bags, and all other official goods. Per item: full official name (verbatim), type, release or pre-order date, price, colours/variants (write "colour names not labelled by the shop" when it does not label them), stock status, official product page link, and the official image directly under the item (see `image-recovery.md`). No new products: write "No new products found this week" explicitly.
- Restocks (sainyuuka) are not new products. Example that caught an error: two evelyn news posts (2026-11-20 and 2026-11-24) were both restock announcements; the brand had no new release that week.
- Pre-order / COMING SOON items stay in every report from first detection until they actually go on sale.
- Bestseller: exactly one per brand. Prefer official sales figures or official ranking No. 1. If sales are not published, mark "sales figures not published" and use the official bestseller/popularity ranking No. 1. If neither exists, mark "cannot be determined reliably" — never infer from social-media heat. In a full 78-brand run, 22 brands had a determinable No. 1.
- Undated brands: when official pages show no release date, keep your own full product list per brand as a baseline and diff it each run; newly appearing items are that run's new products, dated "no official date; new by list comparison; first seen on the check date". Diff key is product code / product URL, never name (one brand had 239 items with 15 repeated names). First capture of a full list only sets the baseline — existing items are not new.
- Keep two records per undated brand: the last complete product list, and a history of every product code/URL ever seen with its first-seen date. An item is new only if it is not in the history; one that disappeared and came back is a return or restock. If pagination or any fetch fails, the capture is incomplete: do not replace the baseline, and report "could not be checked" instead of "No new products found this week". Brands with official dates still use the official date.
- Verify each brand's item count and pagination are fully captured. On HTTP 429 or connection failure, wait for `Retry-After` and retry a limited number of times, stop at an explicit refusal (401/403), and mark whatever stays unverified.
- End the report with a method note: date range (Japan time), source per brand, which brands used baseline diffing, and any gaps.

## Brand list

### Official site + Instagram

1. LIZ LISA (リズリサ)
  - Website www.tokyokawaiilife.jp/shop/liz-lisa
  - International site tokyokawaiilife.com
  - IG
    - Official @lizlisa_tokyokawaiilife
    - Laforet Harajuku @lizlisa_laforetharajuku
  - X @lizlisaofficial

2. Secret Honey (シークレットハニー)
  - Website www.rakuten.co.jp/secrethoney
  - IG @secrethoney_staff(staff account)
  - Blog ameblo.jp/secrethoneybyhoneybunch (dormant)
  - X @SecretHoney_HB

3. 夢展望 / DearMyLove
  - Website dreamvs.jp
  - IG
    - DearMyLove @dearmylove_official
    - Yumetenbo @yumetenbo_official
  - Blog dreamvs.jp/blogs/news
  - X @yume_tenbo

4. NOEMIE (ノエミー)
  - Website palemoba.com
  - IG @noemie_official_
  - X @Noemie_shop

5. ROJITA (ロジータ)
  - Website rlab-store.jp
  - IG @rojita_shibuya(Shibuya 109 store account)
  - X @ROJITA__jp

6. Jamie エーエヌケー
  - Website ailand-store.jp
  - IG @jamieank

7. DimMoire
  - Website www.dimmoire.jp
  - International site acrotokyo-global.com (ACRO TOKYO global store)
  - IG @dimmoire_official
  - Blog www.dimmoire.jp/blog
  - X @_DimMoire_

8. REFLEM (レフレム)
  - Website www.acrotokyo.com/c/reflem
  - International site acrotokyo-global.com (ACRO TOKYO global store)
  - IG @reflem_official
  - X @_REFLEM

9. ililil
  - Website www.acrotokyo.com/c/ililil
  - International site acrotokyo-global.com (ACRO TOKYO global store)
  - IG @ililil_jp
  - X @ililil_jp

10. ACDC RAG
  - Website acdcrag.com
  - IG
    - Official @acdcrag_harajuku
    - Harajuku @acdcrag_harajukustore
  - X @ACDCRAG

11. VOLCAN & APHRODITE
  - Website volcan.fashionstore.jp
  - IG @volcan_official
  - Blog volcan.fashionstore.jp/blog
  - X @volcan_online

12. Whinny (ホワイニー)
  - Website wego.jp/pages/whinny
  - IG @whinny_official

13. TRAVAS TOKYO
  - Website Unconfirmed (was civarize.jp/travas_tokyo.html; civarize.jp showed a registrar parking page on 2026-12-25)
  - International site acrotokyo-global.com (ACRO TOKYO global store)
  - IG @travas_tokyo
  - X @travas_tokyo

14. grounds (グラウンズ)
  - Website grounds-fw.jp
  - International site grounds-fw.com/en
  - IG
    - Official @grounds.official
    - Tokyo flagship @grounds.store001
    - Osaka @grounds.store002
    - Tokyo @grounds.store003.004
  - Blog grounds-fw.jp/blogs/news

15. CFIERCE
  - International site www.cfierce.com
  - IG @cfierce_official

16. 르쥬 (LEJE)
  - Website lejeofficial.com(Korean brand site)
  - IG @leje.official
  - Blog lejeofficial.com/paragraph

17. ミキオサカベ (MIKIOSAKABE)
  - Website mikiosakabejennyfax.store
  - International site mikiosakabejennyfax.store/en
  - IG @mikiosakabe_jennyfax_clothing

18. over print (オーバープリント)
  - Website overprint.store
  - IG @over__official
  - X @overofficial1

19. Candy Stripper (キャンディストリッパー)
  - Website candystripper.jp
  - IG
    - Official @candystripper_official
    - Staff snap @candy_staff_snap
  - Blog candystripper.jp/news_category/press
  - X @_candystripper_

20. 시즈 (SEAZ)
  - Website seaz.kr(Korean brand site)
  - International site en.seaz.kr
  - IG @seaz_official

21. lilLilly (リルリリー)
  - Website lillillyshop.thebase.in
  - IG
    - Official @lillilly_official
    - Harajuku @lillilly__harajuku
    - Shinjuku Lumine EST @lillilly_shinjuku_lumine_est
    - Shibuya 109 @lilicious_lillilly_shibuya109

22. Amilige (アミリージュ)
  - Website a-am-studio.jp
  - International site a-am-studio.jp/en
  - IG
    - Official @amilige_official
    - Laforet Harajuku staff @amilige_harajuku
  - X @officialamilige

23. HEIHEI (ヘイヘイ)
  - Website heihei.thebase.in
  - IG
    - Official @heihei_official
    - Laforet Harajuku @heihei_laforet_harajuku
  - X @heihei_official

24. アクロトーキョー。 / ACRO TOKYO
  - Website www.acrotokyo.com
  - International site acrotokyo-global.com
  - IG
    - Official @acrotokyo_official
    - HEP FIVE Umeda @acrotokyo_umeda
    - Global @acrotokyo_global_official
  - X @acrotokyo

25. Morph8ne
  - International site www.morph8ne.com
  - IG @morph8ne_official

26. LHP (エルエイチピー)
  - Website mix.tokyo/collections/lhp-all
  - IG @lhp_official

27. エルロデオ / EL RODEO
  - Website www.elrodeo.jp
  - IG @elrodeo_official
  - Blog www.elrodeo.jp/blog.html
  - X @ELRODEOmidosuji (store account; no brand account found)

28. Dita (ディータ)
  - Website ditatokyo.jp
  - IG @dita_official(yukata brand)
  - X @Official_DITA

29. Roen (ロエン)
  - Website roen.jp
  - International site roen.store
  - IG @roen_official
  - X @roenofficial

30. mammal (マーマル)
  - Website store-mammal.jp
  - IG @mammal.official
  - X @mammal_official

31. BEFTEY (ビフティー)
  - Website beftey.jp
  - IG @beftey
  - X @beftey

32. jiljil
  - Website jil-jil.com
  - IG @jiljil.official

33. yuenii
  - Website yuenii.theshop.jp
  - IG @yuenii.official

34. CIVARIZE (シヴァーライズ)
  - Website Unconfirmed (was civarize.jp; it showed a registrar parking page on 2026-12-25)
  - IG @civarize_official_web_store(account currently presented under sub-brand RUDOL)
  - X @civarize_jp (retailer/guide evidence only; official site is parked)

35. nyan Me.
  - Website www.nyanme.tokyo
  - IG @nyanme_official
  - Blog www.nyanme.tokyo/blog
  - X @nyanMe_info

36. Hauls
  - Website www.hauls.tokyo
  - IG @hauls_official
  - Blog www.hauls.tokyo/blog
  - X @Hauls_official

37. XU TOKYO
  - Website www.pressingwebshop.com
  - IG @xu_tokyo
  - Blog pressingwebshop.com/blogs/news

38. SCULTURE
  - Website sculture.tokyo
  - International site sculture.tokyo/en
  - IG @sculture.tokyo
  - X @SCULTURE_tokyo

39. iot tokyo (イオット)
  - Website Unconfirmed (was iot-tokyo.shop-pro.jp; it returned 404 on 2026-12-25)
  - IG @iot_tokyo(vintage shop)
  - X @iot_tokyo (retailer/guide evidence only; official shop returns 404)

40. LIBERTY TOKYO (リバティートウキョウ)
  - Website libertytokyo.official.ec
  - IG @libertytokyo2018

41. AVENCHUMU (アバンチュウム)
  - Website avenchumu.com
  - IG @avenchumu
  - X @AVENCHUMU

42. Angelic Pretty (アンジェリックプリティ)
  - Website angelicpretty.com
  - International site angelicpretty-usa.com
  - IG @angelicpretty_shinjuku(Shinjuku store account)
  - X @AP_onlineshop

43. mine by LAFARY
  - Website www.lafary.shop/collections/mine
  - IG
    - Official @lafary_mine
    - Shinjuku @mine_shinjuku_annex
    - Shibuya 109 @lafary_shibuya109
    - Umeda @lafary_hep
  - Blog www.lafary.shop/blogs/mine
  - X @lafary_jp (parent LAFARY account)

44. ToAlice
  - Website www.toalice.co.jp
  - IG @toalicejapan
  - Blog www.toalice.co.jp/news
  - X @toalicejapan

45. HIDOLATRAL THEODOL (イドラタール テオドール)
  - Website hidolatral-theodol.com
  - IG @theodol_tkn
  - X @THEODOL_TKN (from a brand-launch listing; the official site blocked the check)

46. LISTEN FLAVOR
  - Website listenflavor.com
  - IG @listenflavor_official
  - Blog ameblo.jp/ilovelistenflavor
  - X @listenflavor

47. PARIS KID'S
  - Website www.pariskids.jp
  - IG @pariskids_harajuku
  - X @PARISKIDS

48. Fancy Doll
  - Website fancydoll.kawaiishop.jp
  - IG @fancy_doll_8
  - Blog fancydoll.kawaiishop.jp/blog
  - X @fancy_doll_8

49. SNIDEL (スナイデル)
  - Website snidel.com
  - International site snidel.us
  - IG @snidel_official
  - X @snidelofficial (from its PR TIMES release)

50. lunaly
  - Website www.lunaly.jp
  - IG @lunaly_official
  - Blog www.lunaly.jp/blog
  - X @LunalyOfficial

51. QOOZA (クーザ)
  - Website qooza.jp
  - IG @qooza_shop
  - X @QOOZA_JP

52. rurumu:
  - Website www.rurumu.jp
  - IG @rurumu.official
  - Blog www.rurumu.jp/news
  - X @rurumu_official

53. HATRA (ハトラ)
  - Website hatroid.com
  - IG @hatra_official
  - X @hatra_official

54. シーロン / SIIILON
  - Website siiilon.store
  - IG @siiilon_official
  - Blog siiilon.store/blogs/snap

55. BALMUNG (バルムング)
  - Website balmung.shop
  - IG @balmung_tokyo
  - X @hachiBALMUNG

56. LOM TOKYO
  - Website lom.official.ec
  - IG @lom_official.jp

57. NoGenki
  - Website nogenki.com
  - IG @nogenki_official
  - X @Nogenki_offic

58. 儀式 / GISHIKI
  - Website deathangels.shop
  - IG @gishiki_unc
  - X @gishiki_unc

59. Pal elfy (パルエルフィー)
  - Website zozo.jp/shop/palelfy (ZOZOTOWN brand page)
  - IG @palelfy_official

60. Lovilyn (ラヴィリン)
  - Website zozo.jp/brand/lovilyn (ZOZOTOWN brand page)
  - IG @lovilyn_official

61. rumnel: (ルムネル)
  - Website zozo.jp/brand/rumnel (ZOZOTOWN brand page)
  - IG @rumnel_official
  - X @rumnel_official

62. UDAKYO
  - Website zouyilu.fashionstore.jp/categories/2812843 (Zou Yilu brand page)
  - IG @udakyo_official

63. IMVAL (インヴァル)
  - Website qooza.jp/products/list?category_id=1000 (QOOZA brand page)
  - International site imval.store
  - IG @imperfect_valkyrie

64. Grrr the Lipper (ガルルザリッパー)
  - Website acrotokyo.com/c/grrrthelipper (ACRO TOKYO brand page)
  - International site acrotokyo-global.com (ACRO TOKYO global store)
  - IG @official_grrr

### Official site only

65. Ank Rouge (アンクルージュ)
  - Website ailand-store.jp
  - IG @ankrouge_official
  - Blog ailand-store.jp/blogs/%E3%83%8B%E3%83%A5%E3%83%BC%E3%82%B9
  - X @AnkRouge

66. evelyn (エブリン)
  - Website evelyn.tokyo.jp
  - IG @evelyn.official
  - Blog evelyn.tokyo.jp/news
  - X @evelyn_tokyo

67. Amavel (アマベル)
  - Website www.amavel.jp
  - International site amavel.jp/en
  - IG @amavel_official
  - Blog www.amavel.jp/blogs/blog
  - X @_amavel_

68. pium (ピウム)
  - Website piumofficial.com
  - IG @piumofficial
  - Blog piumofficial.com/blogs/news
  - X @pium__official

69. Honey Cinnamon (ハニーシナモン)
  - Website honeycinnamon.jp
  - IG @honey_cinnamon_jp
  - X @honeyc0214

70. MA*RS (マーズ), also written amoebamars / アメーバーマーズ
  - Website lilimpark.jp (LiLimPark, the official shop for MA*RS and Princess Melody: https://lilimpark.jp/html/company.html)
  - Name sources, checked 2026-12-25: https://zozo.jp/brand/ma-rs/ and https://www.fukudb.jp/node/24703 list アメーバーマーズ and MA*RS as one brand (retailer and database evidence, not a statement by the brand)
  - IG @marsofficial_insta
  - X @mars_amoebamars

71. Princess Melody (プリンセスメロディー／プリメロ)
  - Website lilimpark.jp
  - IG @marsofficial_insta
  - X @mars_amoebamars

72. EATME (イートミー)
  - Website runway-webstore.com
  - IG @eatme_japan
  - Blog runway-webstore.com/eatme/bliss
  - X @EATME_tweet

73. maonosuke (まおのすけ)
  - Website maonosuke.base.shop
  - IG @maonosukeee
  - X @maonosukeee_

74. Grimoire (グリモワール)
  - Website grimoire.jp (clothing mail-order ended 2022; now a vintage-wedding business — confirm it still releases clothing before each run)
  - IG @grimoiretokyo
  - X @Grimoiretokyo

### Instagram only

75. deco.and
  - Website Unconfirmed (remake/handmade brand; stockist Attic Days has only a mixed listing, no brand page)
  - IG @deco.and_official

76. FLC (エフエルシー)
  - Website Unconfirmed (Shimamura project brand; limited collab sales only, no brand page)
  - IG @flc___official

77. 404-error
  - Website Unconfirmed (account says coming soon; not yet open)
  - IG @error_404_tokyo
