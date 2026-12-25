# Tracked brands and the new-product / bestseller method

78 brands, verified November–December 2026. Grouped by data completeness: official site + Instagram (65), official site only (10), Instagram only (3). DearMyLove and Yumetenbo are one company and one entry. A brand with no own site but a retailer brand page lists that page as its 官網 with the platform noted, and does not count as Instagram-only. A brand with only an international site labels it 國際官網 directly. Store/staff accounts sit under their parent brand, never as separate entries. Non-fashion accounts found during verification and excluded: MyM (music unit), NSEW (Nintendo goods store), Kosbling (craft supplies), 初恋ショコラティエ (concept café), シンデレラの犬 Project (idol), muchroom (co-op community), メンヘラチャン (character IP).

## Method

- Sources: official brand site, official online shop, official social accounts only. Exclude second-hand goods, fakes, and non-official shops. Anything unverifiable is marked as such, never guessed.
- Per brand, in order: "New products", then "Current bestseller". Never merge brands, never group by style, never summarise with "etc.".
- New products cover clothing, accessories, shoes, bags, and all other official goods. Per item: full official name (verbatim), type, release or pre-order date, price, colours/variants (write "colour names not labelled by the shop" when it does not label them), stock status, official product page link, and the official image directly under the item (see `image-recovery.md`). No new products: write "No new products found this week" explicitly.
- Restocks (sainyuuka) are not new products. Example that caught an error: two evelyn news posts (2026-11-20 and 2026-11-24) were both restock announcements; the brand had no new release that week.
- Pre-order / COMING SOON items stay in every report from first detection until they actually go on sale.
- Bestseller: exactly one per brand. Prefer official sales figures or official ranking No. 1. If sales are not published, mark "sales figures not published" and use the official bestseller/popularity ranking No. 1. If neither exists, mark "cannot be determined reliably" — never infer from social-media heat. In a full 78-brand run, 22 brands had a determinable No. 1.
- Undated brands: when official pages show no release date, keep your own full product list per brand as a baseline and diff it each run; newly appearing items are that run's new products, dated "no official date; new by list comparison; first seen on the check date". Diff key is product code / product URL, never name (one brand had 239 items with 15 repeated names). First capture of a full list only sets the baseline — existing items are not new. Brands with official dates still use the official date.
- Verify each brand's item count and pagination are fully captured. On HTTP 429 or connection failure, retry spaced out or cross-check via official feed/sitemap; mark whatever stays unverified.
- End the report with a method note: date range (Japan time), source per brand, which brands used baseline diffing, and any gaps.

## Brand list

### Official site + Instagram

1. LIZ LISA
  - Website www.tokyokawaiilife.jp/shop/liz-lisa
  - International site tokyokawaiilife.com
  - IG
    - Official @lizlisa_tokyokawaiilife
    - Laforet Harajuku @lizlisa_laforetharajuku
2. Secret Honey
  - Website www.rakuten.co.jp/secrethoney
  - IG @secrethoney_staff(staff account)
3. DearMyLove / Yumetenbo
  - Website dreamvs.jp
  - IG
    - DearMyLove @dearmylove_official
    - Yumetenbo @yumetenbo_official
4. NOEMIE
  - Website palemoba.com
  - IG @noemie_official_
5. ROJITA
  - Website rlab-store.jp
  - IG @rojita_shibuya(Shibuya 109 store account)
6. Jamie エーエヌケー (Jamie ANK)
  - Website ailand-store.jp
  - IG @jamieank
7. DimMoire
  - Website www.dimmoire.jp
  - International site acrotokyo-global.com (ACRO TOKYO global store)
  - IG @dimmoire_official
8. REFLEM
  - Website www.acrotokyo.com/c/reflem
  - International site acrotokyo-global.com (ACRO TOKYO global store)
  - IG @reflem_official
9. ililil
  - Website www.acrotokyo.com/c/ililil
  - International site acrotokyo-global.com (ACRO TOKYO global store)
  - IG @ililil_jp
10. ACDC RAG
  - Website acdcrag.com
  - IG
    - Official @acdcrag_harajuku
    - Harajuku @acdcrag_harajukustore
11. VOLCAN & APHRODITE
  - Website volcan.fashionstore.jp
  - IG @volcan_official
12. Whinny
  - Website wego.jp/pages/whinny
  - IG @whinny_official
13. TRAVAS TOKYO
  - Website civarize.jp/travas_tokyo.html
  - International site acrotokyo-global.com (ACRO TOKYO global store)
  - IG @travas_tokyo
14. grounds
  - Website grounds-fw.jp
  - International site grounds-fw.com/en
  - IG
    - Official @grounds.official
    - Tokyo flagship @grounds.store001
    - Osaka @grounds.store002
    - Tokyo @grounds.store003.004
15. CFIERCE
  - International site www.cfierce.com
  - IG @cfierce_official
16. LEJE
  - Website lejeofficial.com(Korean brand site)
  - IG @leje.official
17. MIKIOSAKABE
  - Website mikiosakabejennyfax.store
  - International site mikiosakabejennyfax.store/en
  - IG @mikiosakabe_jennyfax_clothing
18. over print
  - Website overprint.store
  - IG @over__official
19. CANDY STRIPPER
  - Website candystripper.jp
  - IG
    - Official @candystripper_official
    - Staff snap @candy_staff_snap
20. SEAZ
  - Website seaz.kr(Korean brand site)
  - International site en.seaz.kr
  - IG @seaz_official
21. lilLilly
  - Website lillillyshop.thebase.in
  - IG
    - Official @lillilly_official
    - Harajuku @lillilly__harajuku
    - Shinjuku Lumine EST @lillilly_shinjuku_lumine_est
    - Shibuya 109 @lilicious_lillilly_shibuya109
22. Amilige
  - Website a-am-studio.jp
  - International site a-am-studio.jp/en
  - IG
    - Official @amilige_official
    - Laforet Harajuku staff @amilige_harajuku
23. HEIHEI
  - Website heihei.thebase.in
  - IG
    - Official @heihei_official
    - Laforet Harajuku @heihei_laforet_harajuku
24. ACRO TOKYO
  - Website www.acrotokyo.com
  - International site acrotokyo-global.com
  - IG
    - Official @acrotokyo_official
    - HEP FIVE Umeda @acrotokyo_umeda
    - Global @acrotokyo_global_official
25. Morph8ne
  - International site www.morph8ne.com
  - IG @morph8ne_official
26. LHP
  - Website mix.tokyo/collections/lhp-all
  - IG @lhp_official
27. El Rodeo
  - Website www.elrodeo.jp
  - IG @elrodeo_official
28. Dita
  - Website ditatokyo.jp
  - IG @dita_official(yukata brand)
29. Roen
  - Website roen.jp
  - International site roen.store
  - IG @roen_official
30. mammal
  - Website store-mammal.jp
  - IG @mammal.official
31. BEFTEY
  - Website beftey.jp
  - IG @beftey
32. jiljil
  - Website jil-jil.com
  - IG @jiljil.official
33. yuenii
  - Website yuenii.theshop.jp
  - IG @yuenii.official
34. CIVARIZE
  - Website civarize.jp
  - IG @civarize_official_web_store(account currently presented under sub-brand RUDOL)
35. nyan Me
  - Website www.nyanme.tokyo
  - IG @nyanme_official
36. Hauls
  - Website www.hauls.tokyo
  - IG @hauls_official
37. XU TOKYO
  - Website www.pressingwebshop.com
  - IG @xu_tokyo
38. SCULTURE
  - Website sculture.tokyo
  - International site sculture.tokyo/en
  - IG @sculture.tokyo
39. IOT TOKYO
  - Website iot-tokyo.shop-pro.jp
  - IG @iot_tokyo(vintage shop)
40. LIBERTY TOKYO
  - Website libertytokyo.official.ec
  - IG @libertytokyo2018
41. AVENCHUMU
  - Website avenchumu.com
  - IG @avenchumu
42. Angelic Pretty
  - Website angelicpretty.com
  - International site angelicpretty-usa.com
  - IG @angelicpretty_shinjuku(Shinjuku store account)
43. mine by LAFARY
  - Website www.lafary.shop/collections/mine
  - IG
    - Official @lafary_mine
    - Shinjuku @mine_shinjuku_annex
    - Shibuya 109 @lafary_shibuya109
    - Umeda @lafary_hep
44. ToAlice
  - Website www.toalice.co.jp
  - IG @toalicejapan
45. HIDOLATRAL THEODOL
  - Website hidolatral-theodol.com
  - IG @theodol_tkn
46. LISTEN FLAVOR
  - Website listenflavor.com
  - IG @listenflavor_official
47. PARISKID'S
  - Website www.pariskids.jp
  - IG @pariskids_harajuku
48. Fancy Doll
  - Website fancydoll.kawaiishop.jp
  - IG @fancy_doll_8
49. SNIDEL
  - Website snidel.com
  - International site snidel.us
  - IG @snidel_official
50. lunaly
  - Website www.lunaly.jp
  - IG @lunaly_official
51. QOOZA
  - Website qooza.jp
  - IG @qooza_shop
52. rurumu:
  - Website www.rurumu.jp
  - IG @rurumu.official
53. HATRA
  - Website hatroid.com
  - IG @hatra_official
54. SIIILON
  - Website siiilon.store
  - IG @siiilon_official
55. BALMUNG
  - Website balmung.shop
  - IG @balmung_tokyo
56. LOM TOKYO
  - Website lom.official.ec
  - IG @lom_official.jp
57. NoGenki
  - Website nogenki.com
  - IG @nogenki_official
58. amoebamars
  - Website lilimpark.jp
  - IG @marsofficial_insta
59. GISHIKI
  - Website deathangels.shop
  - IG @gishiki_unc
60. Pal elfy
  - Website zozo.jp/shop/palelfy (ZOZOTOWN brand page)
  - IG @palelfy_official
61. Lovilyn
  - Website zozo.jp/brand/lovilyn (ZOZOTOWN brand page)
  - IG @lovilyn_official
62. rumnel
  - Website zozo.jp/brand/rumnel (ZOZOTOWN brand page)
  - IG @rumnel_official
63. UDAKYO
  - Website zouyilu.fashionstore.jp/categories/2812843 (Zou Yilu brand page)
  - IG @udakyo_official
64. IMVAL
  - Website qooza.jp/products/list?category_id=1000 (QOOZA brand page)
  - International site imval.store
  - IG @imperfect_valkyrie
65. Grrr the Lipper
  - Website acrotokyo.com/c/grrrthelipper (ACRO TOKYO brand page)
  - International site acrotokyo-global.com (ACRO TOKYO global store)
  - IG @official_grrr

### Official site only

66. Ank Rouge
  - Website ailand-store.jp
67. evelyn
  - Website evelyn.tokyo.jp
68. Amavel
  - Website www.amavel.jp
  - International site amavel.jp/en
69. pium
  - Website piumofficial.com
70. Honey Cinnamon
  - Website honeycinnamon.jp
71. MA*RS
  - Website lilimpark.jp
72. Princess Melody
  - Website lilimpark.jp
73. EATME
  - Website runway-webstore.com
74. maonosuke
  - Website maonosuke.base.shop
75. Grimoire
  - Website grimoire.jp (clothing mail-order ended 2022; now a vintage-wedding business — confirm it still releases clothing before each run)

### Instagram only

76. deco.and
  - Website Unconfirmed (remake/handmade brand; stockist Attic Days has only a mixed listing, no brand page)
  - IG @deco.and_official
77. FLC
  - Website Unconfirmed (Shimamura project brand; limited collab sales only, no brand page)
  - IG @flc___official
78. 404-error
  - Website Unconfirmed (account says coming soon; not yet open)
  - IG @error_404_tokyo
