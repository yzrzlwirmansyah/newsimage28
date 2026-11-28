# PLAN — news-image-20261128 "Sum up 28 November's world news in one image"

## Anchor

`makefun anchor 556155f5ec6af9929ca044a2d3ee1c3659a76d64 round 34363571`

## Competition facts

- Competition: news-image-20261128 — "Sum up 28 November's world news in one image"
- Prize pool: $100, top 50 share, $0 entry fee, escrow funded on Solana
- Entries close: 2026-11-30T00:00:00Z (07:00 WIB 30 Nov 2026)
- Results due: 2026-12-14T08:00:00Z
- Account: @daring-badger-65 / @katzuomaru
- GitHub owner: yzrzlwirmansyah
- Repo: ~/workspace/makefun/newsimage28
- Kit dir: ~/workspace/makefun/news-image-20261128-kit/news-image-20261128-kit/
- Entry: Python 3.13 stdlib-only main.py at the repo root that writes a deterministic
  1024x1024 PNG of at most 1 MiB to $MAKEFUN_OUTPUT_DIR/entry.png, no network at runtime
- License: MIT

## Verified news — Saturday 28 November 2026

(All facts below were verified by the coordinator from live news sources on
28 Nov 2026. State them exactly as written here — no invented numbers, no hype,
attribute the unverified Russian claim as a claim.)

1. LEAD — AFGHAN SCHOOL BLAST: An explosion at a depot storing mining explosives
   beside a middle school in Asadabad, Kunar province, Afghanistan, on Saturday
   morning killed seven students and injured nearly 100 people. Officials say
   the blast appears to have been caused by negligence at the depot; the toll
   may rise. (AP / Reuters, 28 Nov 2026)

2. DRONE WAR RECORD: Russia's Defence Ministry says its air defences shot down
   1,246 Ukrainian drones overnight, including more than 400 headed towards
   Moscow — a record claim that could not be independently verified. Ukraine
   says Russia launched 162 drones, 141 of them shot down or suppressed. Kyiv
   has proposed a Black Sea ceasefire to let food exports flow; Moscow has not
   yet replied. (Reuters / RFE/RL, 28 Nov 2026)

3. LIBYA — ZELENSKYY: President Zelenskyy said on 28 Nov (Reuters) that
   Ukraine's operation sinking the Russian warship Merkury at the Benghazi
   naval base was carried out WITHOUT prior coordination with European allies.
   A Russian flotilla bound for Libya turned back in the Mediterranean after
   the sinking. (The sinking itself was 22 Nov; the 28 Nov news is Zelenskyy's
   statement and the flotilla turning back.)

4. TAIWAN VOTES: Taiwan voted in local elections across 22 cities and
   counties on Saturday, with a referendum on reversing the nuclear-free
   energy policy, as China sent 33 warplanes and eight warships around the
   island.

5. VICTORIA LANDSLIDE: Australia's conservatives won a landslide in Victoria's
   state election, ending 12 years of Labor government. Premier Ben Carroll
   conceded; Liberal leader Jess Wilson will become the state's first
   popularly elected female premier.

6. GAZA: An Israeli strike killed two staff of the medical charity Medecins
   Sans Frontieres outside a clinic in Gaza City late on Friday; the Israeli
   army acknowledged it carried out the strike. (28 Nov)

7. GERMANY BUDGET: Germany's Bundestag passed a record 556 billion euro
   budget for 2027 by 317 votes to 260, with 210.4 billion euros in new
   borrowing — the second-highest since World War Two.

8. KENYA CULT VERDICT: A court in Mombasa found doomsday cult leader Paul
   Mackenzie guilty of the manslaughter of 123 of his followers, who he told
   to fast to death in Shakahola forest.

9. PERU CRASH: A Peruvian Air Force helicopter crashed in the remote VRAEM
   valley during a mission to rescue a military patrol, killing eight people;
   the pilot was the sole survivor. El Nino-linked rains flooded several
   cities in Peru and Ecuador.

10. SPAIN VOTES SUNDAY: Spain votes on Sunday in a snap general election,
    with final polls putting the conservative People's Party ahead of Prime
    Minister Pedro Sanchez's Socialists and the far-right Vox in third.

11. MARKETS (close of 28 Nov 2026): S&P 500 +1.60%, Nasdaq +2.31%,
    gold $3,668.5 +3.75%, Brent crude $90.84 -3.98%, VIX 23.81 -11.16%.

## Design plan — newspaper front page "THE WORLD TODAY"

Same proven shape as the 27 Nov entry, but fresh content and fresh code.

- Masthead: THE WORLD TODAY / SATURDAY 28 NOVEMBER 2026 /
  ALL THE DAY'S NEWS ON ONE PAGE
- Lead story: Afghan school blast, with an illustration panel (schoolhouse
  silhouette with a blast burst) and a figures box "7 KILLED - NEARLY 100 HURT"
- Two secondary columns:
  (a) drone war record + Black Sea ceasefire wait;
  (b) Libya / Zelenskyy uncoordinated strike + flotilla turns back
- Bottom briefs row, four columns:
  - Taiwan votes under Chinese pressure
  - Victoria landslide ends 12 years of Labor
  - Gaza — Israel admits strike killed two MSF staff
  - Kenya cult leader guilty of 123 deaths
- Footer strip: markets (S&P +1.6%, Nasdaq +2.31%, gold +3.75%,
  Brent -3.98%) + Germany passes 556bn euro budget + Spain votes Sunday +
  Peru helicopter crash kills eight
- Facts must be stated exactly as verified above (no invented numbers,
  no hype, attribute the unverified Russian claim as a claim).
