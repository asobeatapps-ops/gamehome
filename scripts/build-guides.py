"""Build static game guides from the published catalog and the reviewed guide copy.
Run from this repository: python3 scripts/build-guides.py [--root-site PATH]
No network requests or changes to game sources / API configuration.
"""
from pathlib import Path
from datetime import date
from html import escape as e
import argparse,json
ROOT=Path(__file__).resolve().parents[1]
BASE='https://asobeatapps-ops.github.io'
args=argparse.ArgumentParser();args.add_argument('--root-site',type=Path);args=args.parse_args()
games=[g for g in json.loads((ROOT/'data/games.json').read_text()) if g['status']=='published']
guides=json.loads((ROOT/'data/guides.json').read_text())
assert {g['id'] for g in games}==set(guides),'Update guide copy for each published game.'

def picture(g,prefix='',guide=False):
 c=guides[g['id']]
 source=c.get('guide_image',g['image']) if guide else g['image']
 src=source if source.startswith('https://') else prefix+source
 alt=c.get('image_alt',g['title']+'のプレイ画面') if guide else g['title']+'のプレイ画面'
 return f'<img src="{e(src)}" alt="{e(alt)}" loading="lazy" decoding="async">'
def url(g):return 'guides/'+g['id']+'.html'
def listitems(items):return ''.join('<li>'+e(x)+'</li>' for x in items)
def section_replace(text,start,end,body):
 assert text.count(start)==1 and text.count(end)==1
 before,rest=text.split(start);_,after=rest.split(end)
 return before+start+'\n'+body+'\n'+end+after

out=ROOT/'guides';out.mkdir(exist_ok=True)
for g in games:
 c=guides[g['id']]; title=g['title'];privacy=c.get('privacy','/gamehome/privacy.html')
 other=[x for x in games if x['id']!=g['id'] and x['genre']==g['genre']][:2]
 if not other:other=[x for x in games if x['id']!=g['id']][:2]
 if 'related' in c:
  other=[next(x for x in games if x['id']==id) for id in c['related']]
 related=''.join(f'<li><a href="{e(x["id"])}.html">{e(x["title"])}</a> — {e(guides[x["id"]]["appeal"])}</li>' for x in other)
 caption=c.get('caption','実際のゲーム画面。プレイする状況によって表示は変わります。')
 reviewed=date.fromisoformat(c.get('reviewed','2026-12-01'))
 html=f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{e(title)}の遊び方・見どころ｜ASOBEAT</title><meta name="description" content="{e(c['lead'])}"><link rel="canonical" href="{BASE}/gamehome/{url(g)}"><meta name="theme-color" content="#fbfaff"><link rel="stylesheet" href="../css/style.css?v=20261201-guides"><link rel="stylesheet" href="../css/guides.css?v=20261201-guides"></head>
<body class="guide-page"><a class="guide-skip" href="#guide-main">本文へ移動</a><header class="header"><div class="wrap"><a href="/" class="logo" aria-label="ASOBEAT 公式トップ">ASO<span>BEAT</span> ✦</a><nav class="guide-nav" aria-label="サイト内ナビゲーション"><a href="../#games">ゲーム一覧</a><a href="../#guides">作品紹介</a></nav></div></header>
<main id="guide-main" class="wrap guide-main"><nav class="breadcrumbs" aria-label="現在の位置"><a href="/">公式トップ</a><span aria-hidden="true"> / </span><a href="../#guides">作品紹介</a><span aria-hidden="true"> / </span><span>{e(title)}</span></nav>
<article><header class="guide-heading"><p class="guide-kicker">{e(g['genre'])} · ASOBEAT ORIGINAL GAME</p><h1>{e(title)}</h1><p class="guide-lead">{e(c['lead'])}</p><a class="guide-play" href="{e(g['url'])}">{e(title)}を遊ぶ</a><p class="guide-small">ダウンロード不要。ブラウザで開いて遊べます。</p></header>
<figure class="guide-figure">{picture(g,'../',guide=True)}<figcaption>{e(caption)}</figcaption></figure>
<section class="guide-section"><h2>どんなゲーム？</h2><p>{e(c['overview'])}</p><p class="guide-recommend">{e(c['appeal'])}</p></section>
<section class="guide-section"><h2>遊び方と操作</h2><ol class="guide-steps">{listitems(c['steps'])}</ol></section>
<section class="guide-section"><h2>はじめて遊ぶときのコツ</h2><ul>{listitems(c['tips'])}</ul></section>
<section class="guide-section"><h2>記録・共有と遊ぶ前の確認</h2><p>{e(c['record'])}</p><p>保存する情報や通信については<a href="{e(privacy)}">プライバシーポリシー</a>で確認できます。ブラウザのデータを削除すると端末内の記録が消える場合があります。</p><p>スマートフォンはSafariやChromeなどのブラウザで開いてください。音量を調整してから遊び、操作に困った場合はゲーム内の案内も確認してください。</p></section>
<section class="guide-section guide-next"><h2>気になったら、遊んでみよう</h2><a class="guide-play" href="{e(g['url'])}">{e(title)}を遊ぶ</a><p><a href="../#guides">ほかの作品の遊び方を見る</a></p></section>
<section class="guide-section"><h2>あわせて遊びたい作品</h2><ul>{related}</ul></section>
<p class="guide-small">遊び方の確認・更新：<time datetime="{reviewed.isoformat()}">{reviewed.year}年{reviewed.month}月{reviewed.day}日</time> ／ ASOBEAT</p></article></main>
<footer class="footer"><div class="wrap footer-inner"><div><strong>ASOBEAT</strong> — 日常にアソビのスパイスを。</div><nav aria-label="サイト情報"><a href="/">公式トップ</a> ／ <a href="../">ゲームホーム</a> ／ <a href="../privacy.html">プライバシーポリシー</a> ／ <a href="mailto:asobeat.apps@gmail.com">お問い合わせ</a></nav></div></footer></body></html>
'''
 (out/(g['id']+'.html')).write_text(html)

cards=''.join(f'<article class="guide-preview"><a href="{e(url(g))}">{picture(g)}<div><p class="guide-kicker">{e(g["genre"])}</p><h3>{e(g["title"])}</h3><p>{e(guides[g["id"]]["lead"])}</p><span class="guide-preview-link">遊び方・見どころを読む</span></div></a></article>' for g in games)
body=f'''<section class="section guide-directory" id="guides" aria-labelledby="guides-title"><div class="wrap"><div class="section-head"><div><h2 id="guides-title">作品紹介と<span>遊び方</span></h2><p class="section-sub">何をして遊ぶ？ 操作・ルール・見どころを、始める前にチェック。</p></div></div><p class="guide-directory-intro">ASOBEATの{len(games)}作品を紹介します。目押しの精度を競う、商品を積み上げる、オフィスで結末を探すなど、作品ごとに異なる遊びがあります。気になる作品の紹介を読んでから、そのままゲームへ進めます。</p><div class="guide-preview-grid">{cards}</div><p class="guide-directory-intro">スコアを伸ばしたいなら「スロットを爆発せよ！」、時間を気にせず探索したいなら「情報、漏れすぎ。」、友達と対戦したいなら「漢字おはじき」。作品紹介で操作や記録の扱いを確かめて、自分に合う遊びを選んでください。</p></div></section>
<section class="section guide-help" aria-labelledby="play-help-title"><div class="wrap"><h2 id="play-help-title">遊ぶ前のご案内</h2><details><summary>スマートフォンでも遊べますか？</summary><p>スマートフォンとPC向けのブラウザゲームです。タップやスワイプ、マウス操作など、操作方法は作品ごとに異なります。各作品の紹介ページとゲーム内の説明をご覧ください。3D作品などの動作が重い場合は、ゲームに用意された画質設定も確認してください。</p></details><details><summary>記録やランキングはどう保存されますか？</summary><p>端末内の記録と、通信を使うオンラインランキングがあります。対応状況は作品ごとに異なります。ブラウザのデータ削除で記録が消える場合があり、オンライン登録では名前や記録が公開されることがあります。登録前の案内とプライバシーポリシーをご確認ください。</p></details><details><summary>音を出さずに遊びたいときは？</summary><p>音のある作品は、ゲーム内にサウンド設定が用意されている場合があります。端末の音量も調整してから開始してください。ブラウザの制限により、最初のタップやクリックまで音が鳴らないことがあります。</p></details><details><summary>不具合を見つけたら？</summary><p><a href="mailto:asobeat.apps@gmail.com">asobeat.apps@gmail.com</a>へ、ゲーム名、使っている端末とブラウザ、問題が起きるまでの操作をお知らせください。パスワードやログイン情報は送らないでください。</p></details></div></section>'''
p=ROOT/'index.html';s=p.read_text();s=section_replace(s,'<!-- GAME_GUIDES_START -->','<!-- GAME_GUIDES_END -->',body);p.write_text(s)
if args.root_site:
 site=args.root_site
 selected=['rejibukuro_iranai','jouhou_moresugi','slot_bakuhatu','nou_checker']
 cards=''
 for id in selected:
  g=next(x for x in games if x['id']==id);c=guides[id]
  cards+=f'<article class="spotlight-card"><a href="/gamehome/{url(g)}">{picture(g,"/gamehome/")}<div><p class="eyebrow">{e(g["genre"])}</p><h3>{e(g["title"])}</h3><p>{e(c["lead"])}</p><span>遊び方・見どころを読む</span></div></a></article>'
 content=f'''<section class="content-section" aria-labelledby="spotlight-title"><p class="eyebrow">MEET THE GAMES</p><h2 id="spotlight-title">ひとつの操作から、予想外の展開へ。</h2><p class="section-intro">ASOBEATは、買い物・仕事・ごはん待ちといった身近な場面を、ちょっと大げさな遊びにするブラウザゲームサイトです。公開中の{len(games)}作品から、まずは遊びの異なる4本を紹介します。</p><div class="spotlight-grid">{cards}</div><p><a class="content-link" href="/gamehome/#guides">全{len(games)}作品の紹介と遊び方を見る</a></p></section>
<section class="content-section" aria-labelledby="choose-title"><p class="eyebrow">FIND YOUR PLAY</p><h2 id="choose-title">いま遊びたいのは、どんなゲーム？</h2><div class="choice-grid"><article><h3>短い勝負で記録を伸ばす</h3><p>3回のタイミング操作で威力を競う<a href="/gamehome/guides/choushazai.html">超謝罪会見</a>、30秒のレジ勤務に挑む<a href="/gamehome/guides/oturi_ikura.html">お釣りいくら？</a>。操作に慣れたら、前回の記録を目標に再挑戦できます。</p></article><article><h3>観察して、結末を集める</h3><p>赤いボタンへの行動を変える<a href="/gamehome/guides/osuna_botan.html">押すなって言っただろ！</a>や、時間制限なくオフィスを探索する<a href="/gamehome/guides/jouhou_moresugi.html">情報、漏れすぎ。</a>。言葉を変えて勇者の行動を試す<a href="/gamehome/guides/slime_loop.html">スライムが現れた</a>も、図鑑を埋めながら遊べます。</p></article><article><h3>動きと駆け引きを楽しむ</h3><p>愛犬から家の中を逃げる<a href="/gamehome/guides/gohan_mada.html">ごはんまだ！</a>、漢字のコマを弾く<a href="/gamehome/guides/kanji_ohajiki.html">漢字おはじき</a>。位置や角度を見て動く楽しさがあります。</p></article><article><h3>言葉と結果にツッコミを入れる</h3><p>全10問の4択に答える<a href="/gamehome/guides/nazonazo_houkai.html">なぞなぞ崩壊</a>、名前から脳内を眺める<a href="/gamehome/guides/nou_checker.html">脳内チェッカー</a>。まじめな知識試験や医学的診断ではなく、言葉や発想を楽しむ作品です。</p></article></div></section>
<section class="content-section site-about" aria-labelledby="site-about-title"><p class="eyebrow">ABOUT / SUPPORT</p><h2 id="site-about-title">ASOBEATについて</h2><p>ASOBEATは、ここで紹介しているオリジナルのブラウザゲームを制作・公開しています。「押す」「引っ張る」「選ぶ」といった分かりやすい操作から、思わずもう一度試したくなる展開を目指しています。作品ごとにルールや楽しみ方が違うため、紹介ページでは操作方法だけでなく、最初の一回で意識したいコツもまとめています。</p><p>ゲームはダウンロードせず、公開ページをブラウザで開いて遊べます。記録の保存先やオンライン機能は作品ごとに異なり、ブラウザのデータ削除で端末内の記録が失われる場合があります。<a href="/gamehome/privacy.html">プライバシーポリシー</a>と各ゲームの登録前の案内をご確認ください。</p><p>運営・制作：ASOBEAT。ご意見や不具合の連絡先は<a href="mailto:asobeat.apps@gmail.com">asobeat.apps@gmail.com</a>です。ゲーム名、端末・ブラウザ、問題が起きた操作を添えてお知らせください。</p><p class="content-small">作品紹介の更新：<time datetime="2026-12-13">2026年12月13日</time></p></section>'''
 p=site/'index.html';s=p.read_text();s=section_replace(s,'<!-- GAME_INTRO_START -->','<!-- GAME_INTRO_END -->',content);p.write_text(s)
print(f'Built {len(games)} static guides and catalog introductions.')
