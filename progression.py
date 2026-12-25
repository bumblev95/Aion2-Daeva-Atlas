"""Four practical growth guides with dated, regional source attribution.

Reward targets describe the reviewed Global client. Encounter lessons reuse the
existing KR-source collection; they are not claims of Global gameplay testing.
"""
from html import escape as e
from fieldnotes import BOSSES, KR_SOURCES
import growthvisuals
import guidebrowse
from advancedguides import LUDRA_PATCH, LUDRA_PATCH_REVIEW

REVIEWED = '2026-10-12'
KINAH_REVIEWED = '2026-12-25'
KINAH_PATCH_ID = '6afd5b00ebccad0e4b5bad8b'
KINAH_PATCH = 'https://aion2.plaync.com/en-us/board/update/view?articleId='+KINAH_PATCH_ID
KINAH_PATCH_REVIEW = 'updates/na-'+KINAH_PATCH_ID+'/'
KINAH_MARKET_NOTICE_ID = '6b047f20d65afc4bb5d63c4e'
KINAH_MARKET_NOTICE = 'https://aion2.plaync.com/en-us/board/notice/view?articleId='+KINAH_MARKET_NOTICE_ID
KINAH_KR_RECOVERY_NOTICE_ID = '6b0817f3396627a421ae85a7'
KINAH_KR_RECOVERY_NOTICE = 'https://aion2.plaync.com/ko-kr/board/notice/view?articleId='+KINAH_KR_RECOVERY_NOTICE_ID
KINAH_NA_RMT_NOTICE_ID = '6b1bfad8b91033e0fd94670a'
KINAH_NA_RMT_NOTICE = 'https://aion2.plaync.com/en-us/board/notice/view?articleId='+KINAH_NA_RMT_NOTICE_ID
KINAH_NA_RMT_FOLLOWUP_ID = '6b2db2005afb139813518479'
KINAH_NA_RMT_FOLLOWUP = 'https://aion2.plaync.com/en-us/board/notice/view?articleId='+KINAH_NA_RMT_FOLLOWUP_ID
ROOT = 'guides/'


def reviewed_on(slug):
    return KINAH_REVIEWED if slug == 'kinah-farming' else REVIEWED


GUIDES = [
    ('pet-growth', ('Pet growth & farming', '펫 내실·영혼 파밍'),
     ('Choose a pet family, find its souls and turn collection progress into stats.', '펫 종족별 능력치, 천족·마족 사냥터, 영혼과 이해도 결정의 사용 순서.')),
    ('gear-targets', ('Target gear & enhancement', '목표 장비 획득·강화'),
     ('Pick the dungeon for your missing slot, then decide how far to enhance.', '필요한 장비 부위로 던전을 고르고 강화·돌파·교환에 쓸 재료를 정하세요.')),
    ('dungeon-rewards', ('Dungeon rewards & boss plans', '던전별 공략·보상'),
     ('Six Conquest dungeons: entry gates, target loot, key mechanics and reward uses.', '정복 던전 6종의 입장 기준·목표 보상·핵심 기믹과 클리어 후 사용처.')),
    ('kinah-farming', ('Kinah farming & spending', '키나 파밍·사용처'),
     ('Earn enhancement funds and Market money through the activities that pay each kind.', '강화 비용과 거래소 구매 자금을 구분하고 사명·일일 던전·판매 재료로 모으세요.')),
]

# Each small source summary is original; large source tables are not reproduced.
SOURCES = {
    'kinah-na-patch': (KINAH_PATCH,
        ('NC · November 18 NA currency update', 'NC · 북미 11월 18일 키나 변경'),
        ('NA only; reviewed 2026-11-18. All field-monster Kina becomes bound; the daily 1,000,000 acquisition limit changes to Bound Kina. No live gameplay verification.', '북미 전용 · 2026.11.18 검토. 모든 필드 몬스터 키나와 일일 1,000,000 획득 한도가 귀속 키나로 변경. 인게임 직접 검증 아님.')),
    'kinah-na-world-market': (KINAH_MARKET_NOTICE,
        ('NC · November 25 NA World Market notice', 'NC · 북미 11월 25일 월드 마켓 안내'),
        ('NA only; source reviewed 2026-11-21. World trading starts after November 25 maintenance for Membership users. The publisher states a 20% World sale tax and separate daily limits of 10 World Market and 10 World Exchange (Quna) sale listings. No live gameplay verification.', '북미 전용 · 2026.11.21 원문 검토. 11월 25일 점검 후 멤버십 이용자에게 월드 거래가 열립니다. 공지는 월드 판매 세금 20%, 월드 마켓과 월드 거래소(큐나) 각각 일일 판매 등록 10회를 명시합니다. 인게임 직접 검증 아님.')),
    'kinah-kr-recovery': (KINAH_KR_RECOVERY_NOTICE,
        ('NC · November 27 KR Kina recovery notice', 'NC · 한국 11월 27일 키나 회수 안내'),
        ('KR only; source reviewed 2026-11-27. NC says recovery is scheduled after 11:00 KST for 60 accounts tied to prohibited real-money trading. A recovery larger than the held balance is displayed as negative Kina. No live account verification.', '한국 전용 · 2026.11.27 원문 검토. NC는 현금거래 관련 60개 계정의 키나 회수를 11:00 KST 이후 순차 진행할 예정이며, 회수액이 보유액보다 크면 차액을 마이너스 키나로 표시한다고 밝혔습니다. 실제 계정 직접 검증 아님.')),
    'kinah-na-rmt': (KINAH_NA_RMT_NOTICE,
        ('NC · December 11 NA strengthened RMT enforcement', 'NC · 북미 12월 11일 RMT 조치 강화'),
        ('NA only; source reviewed 2026-12-11. Negative Kina accounts lose Season 1 Ranking rewards. Abyss and Arena entry blocks are planned but explicitly not yet implemented. No live account verification.', '북미 전용 · 2026.12.11 원문 검토. 마이너스 키나 계정은 시즌 1 순위 보상을 받지 못합니다. 어비스·투기장 입장 제한은 계획 중이며 아직 적용되지 않았습니다. 실제 계정 직접 검증 아님.')),
    'kinah-na-rmt-followup': (KINAH_NA_RMT_FOLLOWUP,
        ('NC · December 24 (PST) NA RMT enforcement update', 'NC · 북미 12월 24일(PST) RMT 후속 공지'),
        ('Reviewed 2026-12-25. NC confirms Season 1 reward exclusion and says Abyss and Arena entry restrictions are still in development.', '2026.12.25 검토. NC는 시즌 1 보상 제외가 적용됐으며 어비스·투기장 입장 제한은 개발 중이라고 밝혔습니다.')),
    'mobalytics-beginner': ('https://mobalytics.gg/gamebase/guides/aion-2-beginner-guide',
        ('Mobalytics · beginner upgrades', 'Mobalytics · 초보자 성장 점검'),
        ('Global guide; updated 2026-10-11. Titles, Power Shard material costs and equipment extraction.', '글로벌 공략 · 2026.10.11 수정. 칭호·Power Shard 재료 비용·장비 추출.')),
    'pet-system': ('https://space4games.com/en/games-en/aion-2-pets-guide/',
        ('Space4Games · pet systems', 'Space4Games · 펫 성장 시스템'),
        ('Global play guide; updated 2026-10-10. Owned effects, Insight and Genus Analysis.', '글로벌 플레이 공략 · 2026.10.10 수정. 보유 효과·개별 이해도·종족 분석.')),
    'pet-stats': ('https://www.inven.co.kr/board/aion2/6444/1077',
        ('Inven · Nirr · pet stats', '인벤 Nirr · 펫 능력치·이해도'),
        ('KR community reference; 2026-01-14 revision. Family bonuses, not Global level caps.', '한국 커뮤니티 자료 · 2026.01.14 수정. 종족별 보너스 참고, 글로벌 단계 상한과 구분.')),
    'pet-spawns': ('https://www.inven.co.kr/board/aion2/6444/689',
        ('Inven · Rokah · pet soul locations', '인벤 Rokah · 펫 영혼 획득처 DB'),
        ('KR field locations; 2026-01-16 revision. Six examples, with KR names retained for lookup.', '한국 필드 획득처 · 2026.01.16 수정. 사냥터 6곳을 선별했으며 서버별 명칭·배치는 다를 수 있음.')),
    'odium': ('https://metabot.gg/en/aion-2/dungeons/odylium-repository',
        ('MetaBot · Odylium Repository', 'MetaBot · 오디움 저장소'),
        ('Global client reward reference; Growth Pet Chests. Shared Daily Dungeon entry pool.', '글로벌 클라이언트 보상 자료. 성장 펫 상자·일일 던전 공통 입장 횟수.')),
    'gear': ('https://metabot.gg/en/aion-2/guides/gear-progression-guide',
        ('MetaBot · gear progression', 'MetaBot · 장비 성장 경로'),
        ('Global reference; updated 2026-10-07. Item tiers, crafting and voucher conversions.', '글로벌 참고 · 2026.10.07 수정. 장비 단계·제작·교환권 변환.')),
    'enhance': ('https://metabot.gg/en/aion-2/guides/gear-enhancement-guide',
        ('MetaBot · enhancement', 'MetaBot · 강화·돌파'),
        ('Global client curves reviewed 2026-10-12. Ordinary equipment, not Clash Rune rules.', '2026.10.12 검토한 글로벌 강화표. 일반 장비와 충돌 룬의 실패 규칙 구분.')),
    'entries': ('https://metabot.gg/en/aion-2/guides/dungeon-guide',
        ('MetaBot · dungeon modes and gates', 'MetaBot · 던전 모드·입장 기준'),
        ('Global reference reviewed 2026-10-12. Gates are character totals; reward item levels are different.', '글로벌 참고 · 2026.10.12 검토. 입장 기준은 캐릭터 종합 수치이며 보상 장비 자체의 레벨과 다름.')),
    'kinah': ('https://metabot.gg/en/aion-2/guides/kinah-farming-guide',
        ('MetaBot · Kinah sources and currency types', 'MetaBot · 키나 획득처·화폐 구분'),
        ('Global reference; updated 2026-10-10. Fixed rewards and tradable materials; no live Market prices.', '글로벌 참고 · 2026.10.10 수정. 정해진 보상·판매 가능한 재료, 실시간 거래소 시세 아님.')),
    'depository': ('https://metabot.gg/en/aion-2/dungeons/crobakhis-secret-depository',
        ("MetaBot · Crobakhi’s Secret Depository", 'MetaBot · 크로파킨 비밀 보관소'),
        ('Global score table: 300,000 bound Kinah at 10,000 score; lower scores pay less.', '글로벌 점수별 보상표. 1만 점에 귀속 키나 30만, 낮은 점수는 보상 감소.')),
    'duties': ('https://metabot.gg/en/aion-2/guides/daily-weekly-checklist',
        ('MetaBot · daily and weekly counters', 'MetaBot · 일일·주간 횟수'),
        ('Global reference; updated 2026-10-07. Duty Missions and the shared Daily Dungeon pool.', '글로벌 참고 · 2026.10.07 수정. 사명 횟수·일일 던전 공통 입장 횟수.')),
    'game8': ('https://game8.co/games/Aion-2',
        ('Game8 · AION 2 guide index', 'Game8 · AION 2 공략 목록'),
        ('Public index/search summaries used to discover topics. Full articles were not accessible (HTTP 402); details above use the readable sources.', '공개 목록·검색 요약으로 주제를 찾았습니다. 본문은 HTTP 402로 열리지 않아 세부 내용은 위 열람 가능한 출처로 확인했습니다.')),
}

# Both the gear route and boss pages use these same reviewed reward targets.
DUNGEONS = [
    dict(boss='berk', gate=700, tier=54, db='krao-cave',
         loot=('Rupture weapons · accessories', '크라오 무기·장신구'),
         example='Rupture Claymore', goal=('Weapon / accessory', '무기·장신구'),
         use=('Build your first Conquest weapon; reserve its voucher for a missing slot.', '첫 정복 무기 후보를 확보하고 교환권은 부족한 부위를 채우는 데 남깁니다.')),
    dict(boss='bakarma', gate=700, tier=54, db='draupnir',
         loot=('Bakarma armor · guard', '바카르마 방어구·수호패'),
         example='Bakarma Guard', goal=('Armor / guard', '방어구·수호패'),
         use=('Replace weak armor slots; compare the guard conversion before repeating for one drop.', '낮은 방어구 부위를 교체합니다. 수호패가 안 나오면 교환권 변환도 비교하세요.')),
    dict(boss='auldor', gate=1400, tier=70, db='urugugu-canyon',
         loot=('Aulamus weapons · accessories', '우루구구 무기·장신구'),
         example='Aulamus Greatsword', goal=('Weapon / accessory', '무기·장신구'),
         use=('Upgrade the damage side of your set; keep Wrathful materials for crafting or a Market sale.', '무기·장신구를 다음 단계로 올립니다. 제작 재료는 직접 제작과 거래소 판매 중 목적을 정하세요.')),
    dict(boss='vakron', gate=1400, tier=70, db='vakron-sky-island',
         loot=('Vakron armor · guard', '바크론 방어구·수호패'),
         example='Vakron Guard', goal=('Armor / guard', '방어구·수호패'),
         use=('Fill armor gaps beside the Urugugu weapon route; target the slot you are still wearing at a lower tier.', '우루구구 무기 파밍과 병행해 방어구를 채웁니다. 아직 낮은 단계인 부위부터 교체하세요.')),
    dict(boss='kromede', gate=2100, tier=86, db='fire-temple',
         loot=('Enraged Kromede weapons · accessories', '분노한 크로메데 무기·장신구'),
         example='Enraged Kromede Claymore', goal=('Weapon / accessory', '무기·장신구'),
         use=('Keep a weapon you intend to enhance further; Wrathful Ego also feeds high-tier Dragon Lord crafts.', '오래 사용할 무기를 고르고 강화 계획을 세웁니다. Wrathful Ego는 상위 용제 제작에도 쓰입니다.')),
    dict(boss='nuakum', gate=2100, tier=86, db='ferocious-horn-den',
         loot=('Nuakum armor · guard', '누아쿰 방어구·수호패'),
         example='Nuakum Guard', goal=('Armor / guard', '방어구·수호패'),
         use=('Complete the armor side of this tier; compare a voucher conversion with another random drop.', '같은 단계의 방어구를 완성합니다. 필요한 부위는 추가 파밍과 교환권 변환을 함께 비교하세요.')),
]
for d in DUNGEONS:
    d['encounter'] = next(b for b in BOSSES if b['id'] == d['boss'])
    SOURCES[d['db']] = ('https://metabot.gg/en/aion-2/dungeons/'+d['db'],
        ('MetaBot · '+d['encounter']['dungeon'][0], 'MetaBot · '+d['encounter']['dungeon'][1]),
        ('Global Conquest loot reference; reviewed 2026-10-12. Listed drops are not guaranteed.', '글로벌 정복 보상 자료 · 2026.10.12 검토. 목록에 있는 장비가 매번 확정 지급되지는 않음.'))

PET_ROUTES = [
    ('elyos', 'lupilini', ('Modified Lupilini', '개조된 루필리니'), 'Cogni',
     ('Kuraka Hill Path · NE', '쿠라카 언덕길 · 천족 2시'), ('Lupilini Test Subject', '루필리니 실험체')),
    ('elyos', 'birota', ('Birota', '비로타'), 'Cogni',
     ('Eastern Tolbas Forest · SW', '톨바스 숲 동부 · 천족 8시'), ('Wandering Birota', '방랑 비로타')),
    ('elyos', 'kalnip', ('Modified Kalnip', '개조된 칼니프'), 'Fera',
     ('Verteron Fortress Ruins · central west', '베르테론 요새 폐허 · 천족 중앙 9시'), ('Fierce Kalnip', '난폭한 칼니프')),
    ('asmodian', 'manduri', ('Manduri Fighter', '만두리 싸움꾼'), 'Cogni',
     ('Black Claw Village · SE', '검은발톱 부락 · 마족 5시'), ('Black Claw Manduri Fighter', '검은발톱 만두리 전투병')),
    ('asmodian', 'mumu', ('Mumu Worker', '무무 일꾼'), 'Cogni',
     ('Dranaktus · NE', '드라낙투스 · 마족 1시'), ('Mumu Worker', '무무 일꾼')),
    ('asmodian', 'spider', ('Dry Branch Spider', '마른 가지 거미'), 'Fera',
     ('Nameless Graveyard · NW', '이름없는 묘지 · 마족 11시'), ('Dry Branch Spider', '마른 가지 거미')),
]

WALKTHROUGHS = {
    'berk': ('Left boss → right boss → central Seal Guardian → final room; fly across the gap.', '왼쪽 보스 → 오른쪽 보스 → 중앙 봉인 수호자 → 최종 방. 낙사 구간은 비행해서 건넙니다.'),
    'bakarma': ('Open the entrance control, glide left to the first boss, then use updrafts and the activated wind path.', '입구 제어장치 작동 후 왼쪽 보스로 활강합니다. 이후 용오름과 활성화한 바람길로 진행합니다.'),
    'auldor': ('Upper boss → lower boss → defeat the Wind Mage → follow the wind paths to Auldor.', '위쪽 보스 → 아래쪽 보스 → 바람술사 처치 → 열린 바람길을 따라 아울도르로 이동합니다.'),
    'vakron': ('Break the rock barrier, defeat the Odyle Rock Spirit and follow the wind route; place four elements at the final altar.', '돌벽·오드 바위 정령 구간을 지나 바람길로 이동합니다. 마지막 제단에는 원소 4개를 모아 올립니다.'),
    'kromede': ('Bring cleansing potions for burns. Agree who activates the cooling controls before regrouping at bosses.', '화상 해제용 치유 물약을 준비합니다. 냉각수 제어기를 작동할 인원을 나눈 뒤 보스 앞에서 합류합니다.'),
    'nuakum': ('Bomb the wall → first boss → break the left wall → totem → necromancer → updraft to the final boss.', '폭탄으로 벽 파괴 → 첫 보스 → 왼쪽 벽 파괴 → 토템 → 강령술사 → 용오름으로 최종 보스에 도착합니다.'),
}

SECTION_NAV = {
    'pet-growth': [('pet-visual', ('Soul routes', '영혼 사용 그림')), ('pet-families', ('Which pet?', '어떤 펫?')), ('pet-farming', ('Farming locations', '사냥터')), ('pet-spending', ('Spend materials', '재료 사용'))],
    'gear-targets': [('gear-ladder', ('Target gear', '목표 장비')), ('gear-investment', ('Enhancement order', '강화 순서')), ('gear-materials', ('Materials', '재료 획득처')), ('gear-fallbacks', ('Vouchers & crafting', '교환·제작'))],
    'dungeon-rewards': [('dungeon-visual', ('Choose a run', '갈 던전 고르기')), ('dungeon-plans', ('Dungeon plans', '던전별 공략')), ('dungeon-after', ('Use the rewards', '보상 사용'))],
    'kinah-farming': [('kinah-types', ('Currency types', '키나 종류')), ('kinah-fixed', ('Fixed rewards', '보상 수입')), ('kinah-market', ('Market sales', '판매 재료')), ('kinah-plan', ('Today’s plan', '오늘 할 일'))],
}


class View:
    def __init__(self, lang, base):
        self.k = lang == 'ko'
        self.r = base + ('ko/' if self.k else '')
    def t(self, en, ko):
        return ko if self.k else en
    def p(self, pair):
        return e(pair[self.k])
    def a(self, route, label, css=''):
        return f'<a class="{css}" href="{self.r+route}">{label} →</a>'
    def cite(self, *keys):
        return '<p class="progress-cite">'+self.t('Sources: ', '출처: ')+ ' · '.join(f'<a href="#growth-source-{key}">{self.p(SOURCES[key][1])}</a>' for key in keys)+'</p>'
    def section(self, id, title, intro, body):
        return f'<section class="progress-section" id="{id}"><header><h2>{self.p(title)}</h2><p>{self.p(intro)}</p></header>{body}</section>'
    def cards(self, items):
        return '<div class="progress-cards">'+''.join(f'<article><h3>{self.p(title)}</h3><p>{self.p(copy)}</p></article>' for title, copy in items)+'</div>'
    def sources(self, keys, reviewed=REVIEWED):
        return f'<details class="progress-sources" id="growth-sources"><summary>{self.t("Sources, region and review date", "출처·적용 서버·검토일")} · {reviewed}</summary><p>{self.t("Priorities are editorial suggestions. Global database values and dated KR field reports are labelled separately. This is not a live account tracker.", "우선순위는 자료를 종합한 편집상 제안입니다. 글로벌 DB 수치와 한국 플레이 공략의 적용 범위를 나눠 표시했으며 실시간 캐릭터 정보는 아닙니다.")}</p><ul>'+''.join(f'<li id="growth-source-{key}"><a href="{e(SOURCES[key][0])}" target="_blank" rel="noopener noreferrer">{self.p(SOURCES[key][1])} ↗</a><p>{self.p(SOURCES[key][2])}</p></li>' for key in dict.fromkeys([*keys, 'game8']))+'</ul></details>'


def gateway(lang, base):
    v = View(lang, base)
    return f'<section class="growth-guide-links" aria-label="{v.t("Four growth guides", "성장 상세 공략 4가지")}"><h2>{v.t("Make your next upgrade concrete", "다음 성장 목표, 구체적으로 골라보세요")}</h2><div>'+''.join(f'<a data-growth-guide="{slug}" href="{v.r}{ROOT}{slug}/"><span>0{i}</span><strong>{v.p(title)}</strong><small>{v.p(desc)}</small></a>' for i,(slug,title,desc) in enumerate(GUIDES,1))+'</div></section>'


def banner(lang, base, slug):
    v = View(lang, base)
    _, title, desc = next(g for g in GUIDES if g[0] == slug)
    return f'<a class="endgame-gateway growth-gateway" href="{v.r}{ROOT}{slug}/"><strong>{v.p(title)}</strong><span>{v.p(desc)} →</span></a>'


def pet_guide(v):
    t = v.t
    family_rows = [
        ('Cogni · 지성', ('HP · Critical Hit', '생명력·치명타'), ('Start here when improving offensive collection stats.', '치명타 내실을 채우려면 우선 검토')),
        ('Fera · 야성', ('Ground mount speed · Accuracy', '탑승물 지상 이동 속도·명중'), ('Prioritize missing pets when attacks miss.', '공격이 빗나간다면 미보유 펫부터 검토')),
        ('Natura · 자연', ('SP · Critical Resistance', '정신력·치명타 저항'), ('Fill after your immediate combat-stat gaps.', '급한 공격 능력치를 채운 뒤 수집 확대')),
        ('Varian · 변형', ('Mount sprint SP cost · Evasion', '탑승물 질주 정신력 소모·회피'), ('A collection and utility branch to build alongside other routes.', '다른 동선과 함께 챙길 수집·편의 성장')),
    ]
    rows = ''.join(f'<tr><th scope="row">{e(name)}</th><td data-label="{t("Bonus family", "보너스 방향")}">{v.p(bonus)}</td><td data-label="{t("Our priority", "선택 기준")}">{v.p(why)}</td></tr>' for name,bonus,why in family_rows)
    families = f'<div class="progress-table"><table><thead><tr><th>{t("Genus", "펫 종족")}</th><th>{t("Owned bonuses as pets grow", "성장하며 얻는 보유 효과")}</th><th>{t("Which to work on", "어떤 상황에 챙길까")}</th></tr></thead><tbody>{rows}</tbody></table></div>'+v.cite('pet-stats')
    farms = ''
    for faction, label, zone in [('elyos', ('Elyos', '천족'), 'Verteron'), ('asmodian', ('Asmodian', '마족'), 'Altgard')]:
        cards = ''
        for _, id, pet, family, place, monster in [p for p in PET_ROUTES if p[0] == faction]:
            korean = '' if v.k else f'<small class="progress-alias">KR: {e(pet[1])} · {e(place[1])} · {e(monster[1])}</small>'
            cards += f'<article id="pet-{id}"><span class="progress-chip">{family} · {t("KR location", "한국 위치 참고")}</span><h4>{v.p(pet)}</h4><dl><div><dt>{t("Go to", "사냥터")}</dt><dd>{v.p(place)}</dd></div><div><dt>{t("Defeat", "대상 몬스터")}</dt><dd>{v.p(monster)}</dd></div><div><dt>{t("You gain", "얻는 것")}</dt><dd>{v.p(pet)} {t("souls → pet Insight", "영혼 → 개별 이해도")}</dd></div></dl>{korean}</article>'
        farms += f'<section class="pet-faction" id="pet-{faction}"><div class="progress-subhead"><h3>{v.p(label)}</h3>{v.a("maps/?zone="+zone,t("Open region map", "지역 지도 열기"))}</div><div class="progress-cards">{cards}</div></section>'
    farms += '<p class="progress-note">'+t('These are dated KR spawn references, not measured farming routes. English pet/location labels here are reading aids; use the retained KR names with the original DB. Our region map shows travel points, not pet-spawn pins.', '위치는 한국 공략의 사냥터 예시입니다. 시간당 수급량을 측정한 최적 동선은 아닙니다. 지역 지도는 이동 거점 확인용이며 펫 출현 좌표를 표시하지 않습니다.')+'</p>'+v.cite('pet-spawns')
    budget = v.cards([
        (('Souls first; expensive rerolls later', '영혼 수집부터, 고비용 재분석은 나중에'),
         ('Pick one missing pet or the next Insight level before hunting. Leave when that goal is reached; add another family when it addresses your current stat gap.', '사냥 전에 미보유 펫 하나나 다음 이해도 단계를 목표로 잡으세요. 목표를 채우면 다른 펫으로 옮겨 부족한 능력치를 넓게 보완합니다.')),
        (('Lock only a roll worth keeping', '남길 옵션을 정한 뒤 잠그기'),
         ('Locked slots raise analysis costs. Decide the stat and a Kinah/crystal limit before rerolling; an automatic grade stop does not guarantee the stat you wanted.', '옵션을 잠글수록 분석 비용이 늘어납니다. 원하는 능력치와 결정·키나 한도를 먼저 정하세요. 자동 분석의 등급 정지는 원하는 능력치까지 보장하지 않습니다.')),
        (('Use a dungeon when souls are the goal', '일일 던전도 펫 성장에 사용'),
         ('Odylium Repository awards Growth Pet Chests. It shares entries with the stone and Kinah dungeons, so choose it when pets are your next upgrade.', '오디움 저장소의 성장 펫 상자로 영혼을 보충합니다. 강화석·키나 던전과 입장 횟수를 공유하니 오늘 필요한 보상으로 선택하세요.')),
    ])+v.a('routines/#daily-choice-odium',t('Compare Daily Dungeon rewards', '일일 던전 보상 비교'),'progress-action')+v.cite('pet-system','odium')
    return (
        '<div id="pet-growth-loop">'+growthvisuals.pet(v)+v.cite('pet-system')+'</div>'+
        v.section('pet-families', ('Choose the stat you are missing', '부족한 능력치로 종족 선택'),
                  ('Bonus families below follow the KR guide. Do not carry its numerical level caps into another region.', '아래는 한국 자료의 보너스 방향입니다. 단계별 수치·상한을 다른 서버에 그대로 적용하지 않습니다.'), families)+
        v.section('pet-farming', ('Where to get the souls', '어디서 누구를 잡을까?'),
                  ('Start with reachable home-faction locations. Each target below names both the pet and the monster that supplies its soul.', '먼저 이동 가능한 자기 진영 필드부터 고르세요. 키울 펫과 영혼을 주는 몬스터를 함께 적었습니다.'),
                  f'<nav class="progress-jumps" aria-label="{t("Pet farming faction", "펫 사냥터 진영")}"><a href="#pet-elyos">{t("Elyos locations", "천족 사냥터")}</a><a href="#pet-asmodian">{t("Asmodian locations", "마족 사냥터")}</a></nav>'+farms)+
        v.section('pet-spending', ('Turn materials into useful stats', '모은 재료를 성장으로 바꾸는 순서'),
                  ('Global play reports reviewed here show individual Insight capped at 3; the dated KR guide describes levels up to 5. Use your region’s track.', '확인한 글로벌 플레이 공략은 개별 이해도 3단계, 한국 자료는 5단계까지 설명합니다. 자신의 서버 성장 단계를 기준으로 진행하세요.'), budget)+
        v.sources(['pet-system','pet-stats','pet-spawns','odium']))


def gear_guide(v):
    t=v.t
    ladder=growthvisuals.dungeon_picker(v,DUNGEONS)+v.cite('entries','gear')
    invest=v.cards([
        (('First: a useful Unique at +10', '먼저: 사용할 유일 장비 +10'),
         ('For ordinary Unique gear, +0 to +10 is guaranteed in the cited Global curve. Build the weapon you will use, then patch armor gaps that block survival or entry.', '글로벌 참고표의 일반 유일 장비는 +0~+10이 확정 구간입니다. 사용할 무기를 먼저 갖추고 생존·입장에 부족한 방어구를 보완하세요.')),
        (('Then: one long-lived weapon to +15', '다음: 오래 쓸 무기 +15'),
         ('Above +10, ordinary enhancement can fail and consume stones and Kinah. Reserve the next upgrade’s budget before committing to one weapon.', '+10 이후에는 실패하며 강화석·키나를 소모할 수 있습니다. 다음 장비를 살 비용까지 모두 쓰기 전에, 계속 쓸 무기 하나의 투자 한도를 정하세요.')),
        (('Finally: amplification and fine rolls', '그 뒤: 돌파·세부 옵션'),
         ('Eligible max-enhanced Unique gear uses Amplify Stones and Kinah. Add expensive Manastone rolls after settling on the base item.', '돌파 가능한 유일 장비를 최대 강화한 뒤 돌파석·키나를 씁니다. 마석의 고비용 옵션 투자는 오래 쓸 장비를 정한 후 진행하세요.')),
    ])+'<p class="progress-note">'+t('Ordinary failed enhancement loses materials, not levels. Clash Runes can lose a level; amulets and belts use their own scroll track. These rules are not interchangeable.', '일반 장비의 강화 실패는 재료 손실이며 강화 단계 하락은 아닙니다. 충돌 룬은 단계가 내려갈 수 있고 아뮬렛·허리띠는 별도 주문서를 쓰므로 같은 규칙으로 계산하지 마세요.')+'</p>'+v.cite('enhance')
    materials=[
        (('Enhance Stones + Kinah', '강화석 + 키나'), ('Bio-Research Base / quests + Duty Missions', '데바 생체연구기지·퀘스트 + 사명'), ('Ordinary enhancement', '일반 장비 강화'), 'routines/#daily-choice-bio'),
        (('Amplify Stone Fragments', '돌파석 조각'), ('Conquest / Transcendence / Sanctuary rewards', '정복·초월·성역의 해당 보상'), ('Substance Morph → Amplify Stones → eligible max-enhanced gear', '물질 변환으로 돌파석 → 최대 강화한 해당 장비 돌파'), 'routines/#reward-stone'),
        (('Amulet / belt scrolls', '아뮬렛·허리띠 주문서'), ('KR: Monolith resonance / garrison completion', '한국 참고: 모노리스 공명·주둔지 완료'), ('Enhance the matching special slot', '해당 특수 부위 강화'), 'gear/#enhancement-materials'),
    ]
    rows=''.join(f'<tr><th scope="row">{v.p(mat)}</th><td data-label="{t("Source", "획득처")}">{v.p(where)}</td><td data-label="{t("Use", "사용처")}">{v.p(use)}<br>{v.a(url,t("Open farming route", "획득 동선"))}</td></tr>' for mat,where,use,url in materials)
    supply=f'<div class="progress-table"><table><thead><tr><th>{t("What is missing", "부족한 재료")}</th><th>{t("Where to farm", "어디서 얻나")}</th><th>{t("Next action", "얻은 뒤 할 일")}</th></tr></thead><tbody>{rows}</tbody></table></div>'+v.cite('enhance')
    fallback=v.cards([
        (('Missing guard or armor', '수호패·방어구가 안 나올 때'),
         ('Draupnir, Vakron and Ferocious Horn vouchers have guard and armor-chest conversions. Compare the recipe’s Kinah cost with another run.', '드라웁니르·바크론·사나운 뿔 교환권은 수호패와 방어구 상자 변환에 쓰입니다. 재료와 키나 비용을 보고 추가 파밍과 비교하세요.')),
        (('Wrong weapon or missing accessory', '다른 직업 무기·부족한 장신구'),
         ('The weapon-side dungeons have accessory-chest recipes and weapon-selection conversions. A weapon swap also needs the matching dungeon weapon; a voucher alone is not a free weapon.', '무기 쪽 던전에는 장신구 상자와 무기 선택 변환이 있습니다. 무기 교환에는 해당 던전 무기도 필요하므로 교환권만으로 무기를 받는 것으로 생각하면 안 됩니다.')),
        (('Planning past this ladder', '다음 단계까지 준비할 때'),
         ('The November 18 NA patch adds Ludra Easy and sets the combined Ludra weapon/guard rate to 15% on all three difficulties. It still does not publish reward item levels or individual item rates. The 2,800 / 3,000 values are character entry totals, not one item’s level.', '11월 18일 북미 패치는 루드라 쉬움을 추가하고 세 난도의 루드라 무기/가더 합산 확률을 15%로 정했습니다. 보상 장비 레벨과 개별 아이템 확률은 공개하지 않았습니다. 2,800·3,000은 개별 장비 레벨이 아니라 캐릭터 입장 종합 수치입니다.')),
    ])+v.cite('gear')+v.a(LUDRA_PATCH_REVIEW,t('NA November 18 patch summary', '북미 11월 18일 패치 요약'),'progress-action')+v.a(ROOT+'endgame-crafts/#craft-na-ludra',t('NA rewards and verification checks', '북미 보상·검증 항목'),'progress-action')
    return (
        '<div class="progress-callout"><strong>'+t('Entry total ≠ one item’s level', '입장 종합 수치 ≠ 장비 한 개의 레벨')+'</strong><p>'+t('700 / 1,400 / 2,100 are character entry gates for the Conquest pairs below. 54 / 70 / 86 are the target items’ own levels. The ladder is a Global reference, not a current KR best-in-slot list.', '아래 700·1,400·2,100은 정복 입장에 필요한 캐릭터 종합 수치, 54·70·86은 보상 장비 자체의 레벨입니다. 글로벌 성장 참고이며 현재 한국 서버의 최종 장비표가 아닙니다.')+'</p></div>'+
        '<div id="gear-ladder">'+ladder+'</div>'+
        v.section('gear-investment', ('How far should this item go?', '이 장비에 어디까지 투자할까?'),
                  ('Our order prioritizes a usable set before expensive finishing work.', '사용 가능한 장비 구성을 갖춘 뒤 세부 강화에 투자하는 순서를 권합니다.'), invest)+
        v.section('gear-materials', ('Match each upgrade to its supply route', '강화에 필요한 재료와 획득처'), ('Go to the content that supplies the material you lack.', '부족한 재료를 주는 콘텐츠로 연결합니다.'),supply)+
        v.section('gear-fallbacks', ('When the target will not drop', '목표 장비가 안 나올 때의 대안'), ('Keep vouchers and compare conversions before discarding spare equipment.', '여분 장비를 정리하기 전에 교환권·물질 변환 재료로 쓸 수 있는지 확인하세요.'),fallback)+
        v.section('gear-small-wins', ('Three more checks before spending', '추가 투자 전, 가볍게 챙길 세 가지'),
                  ('Small checks from the reviewed Global beginner guide.', '검토한 글로벌 초보자 공략에서 더 챙길 수 있는 항목입니다.'),growthvisuals.small_wins(v)+v.cite('mobalytics-beginner'))+
        v.a(ROOT+'kinah-farming/',t('Fund this enhancement plan', '강화 비용 모으는 방법'),'progress-action')+
        v.sources(['gear','enhance','entries','mobalytics-beginner']+[d['db'] for d in DUNGEONS]))


def dungeon_brief(lang, base, boss_id):
    v=View(lang,base);t=v.t
    d=next(d for d in DUNGEONS if d['boss']==boss_id)
    scope=t('GLOBAL · LEGACY NORMAL REFERENCE', '글로벌 · 기존 일반 참고자료') if boss_id in ('auldor','vakron') else t('GLOBAL · CONQUEST TARGET', '글로벌 · 정복 보상 목표')
    return f'<aside class="dungeon-reward-brief"><span>{scope}</span><h2>{v.p(d["loot"])}</h2><p>{t("Lv 45 · entry total", "45레벨 · 입장 종합 수치")} {d["gate"]:,} · {t("reward item level", "보상 장비 레벨")} {d["tier"]}</p><p>{v.p(d["use"])}</p>{v.a(ROOT+"dungeon-rewards/#dungeon-"+d["encounter"]["slug"],t("Reward details and sources", "보상 상세·출처"))}<small>{t("Reviewed 2026-10-12. Boss lessons below use the separately labelled KR source guides.", "2026.10.12 검토. 아래 보스 패턴은 별도로 표시한 한국 공략 기준입니다.")}</small></aside>'


def dungeon_guide(v):
    t=v.t
    index=''.join(f'<a href="#dungeon-{d["encounter"]["slug"]}"><strong>{v.p(d["encounter"]["dungeon"])}</strong><span>{d["gate"]:,} · {v.p(d["goal"])}</span></a>' for d in DUNGEONS)
    cards=''
    keys=['entries']
    for d in DUNGEONS:
        b=d['encounter']; keys.append(d['db'])
        # Preserve the source collection's exact cue/action pairing.
        moves=''.join(f'<li><strong>{v.p(m["cue"])}</strong><span>{v.p(m["action"])}</span></li>' for m in b['mechanics'])
        source_ids=list(dict.fromkeys(m['source'] for m in b['mechanics']))
        refs=' · '.join(f'<a href="{e(KR_SOURCES[s]["url"])}" target="_blank" rel="noopener noreferrer">{e(KR_SOURCES[s]["publisher"])} · {KR_SOURCES[s]["date"]} ↗</a>' for s in source_ids)
        na_entry = ''
        if d['db'] == 'fire-temple':
            note = t('NA Normal: NC lists the temporary extra item-level check as resolved. Confirm the current entry requirements in the NA client; the Global reference above has not been replaced.',
                     '북미 보통: NC는 임시 추가 아이템 레벨 검사 오류를 해결 목록에 올렸습니다. 현재 입장 조건은 북미 클라이언트에서 확인하세요. 위 글로벌 참고 수치는 교체하지 않았습니다.')
            url = 'https://aion2.plaync.com/en-us/board/notice/view?articleId=6b2163b3aed1d8f879da6f46'
            na_entry = f'<p>{e(note)} <a href="{url}" target="_blank" rel="noopener noreferrer">NC ↗</a></p>'
        cards+=f'''<article class="dungeon-plan" id="dungeon-{b['slug']}"><header><span class="progress-chip">{t('GLOBAL · CONQUEST', '글로벌 · 정복')}</span><h3>{v.p(b['dungeon'])}</h3><p>{t('Entry: Lv 45, total item level', '입장: 45레벨, 종합 아이템 레벨')} <b>{d['gate']:,}</b></p>{na_entry}</header><div class="dungeon-plan-body"><div class="dungeon-loot"><span class="progress-label">{t('TARGET REWARD', '목표 보상')}</span><h4>{v.p(d['loot'])}</h4><p>{t('Unique · item level', '유일 · 장비 레벨')} {d['tier']}<br><small>{t('DB example', 'DB 예시')}: {e(d['example'])}</small></p><p>{v.p(d['use'])}</p>{v.cite(d['db'])}</div><div class="dungeon-response"><span class="progress-label">{t('KR CONQUEST LESSON', '한국 정복 패턴 참고')}</span><p class="dungeon-route-note"><strong>{t('Route / preparation', '동선·준비')}</strong>{v.p(WALKTHROUGHS[b['id']])}</p><h4>{v.p(b['name'])}</h4><ul>{moves}</ul>{v.a('dungeons/'+b['slug']+'/',t('Watch the patterns and movement', '패턴·이동 애니메이션 보기'),'progress-action')}<p class="progress-cite">{refs}</p></div></div></article>'''
    after=v.cards([
        (('Equip the useful drop', '목표 장비는 교체 후보로'),
         ('Compare the new base item with your enhanced equipment. A higher base tier is a reason to compare, not a reason to discard the old item immediately.', '새 장비와 현재 강화한 장비를 비교합니다. 보상 장비의 기본 단계가 높아도 지금 장비를 바로 버리기 전에 강화 비용·옵션까지 보세요.')),
        (('Keep the matching voucher', '교환권은 부족한 부위에'),
         ('Save the dungeon-specific voucher for the recipe that fills your missing slot; leave enough Kinah for conversion.', '던전별 교환권은 부족한 부위를 채우는 레시피에 사용합니다. 변환 키나도 함께 남겨두세요.')),
        (('Use or sell crafting drops', '제작 재료는 사용·판매 결정'),
         ('Keep inputs for your planned craft. Compare tradable surplus with current Market listings instead of treating every dungeon item as sellable.', '목표 제작에 필요한 재료는 보관합니다. 남은 재료는 거래 가능 여부와 거래소 시세를 비교해 판매하세요. 모든 던전 장비가 판매 가능한 것은 아닙니다.')),
    ])+v.a(ROOT+'gear-targets/#gear-fallbacks',t('Equipment and voucher routes', '장비·교환권 사용 경로'),'progress-action')+v.a(ROOT+'kinah-farming/#kinah-market',t('Tradable material examples', '판매 재료 예시'),'progress-action')+v.cite('gear','kinah')
    return (
        '<div class="progress-callout"><strong>'+t('Pick your reward before spending an entry', '입장 전에 보상부터 고르세요')+'</strong><p>'+t('Loot and entry gates below use the Global database; movement lessons come from dated KR Conquest guides. Exploration has different gates/rewards. Reward counters and cube energy are separate from these level gates.', '보상·입장 기준은 글로벌 DB, 패턴 대응은 한국 정복 공략 기준입니다. 탐험 난이도의 조건·보상과 섞지 마세요. 보상 횟수와 큐브 오드는 아래 입장 레벨과 별도로 확인합니다.')+'</p>'+v.a('routines/#routine-conquest',t('Entries and energy planning', '입장·보상 횟수와 오드 계획'))+'</div>'+
        growthvisuals.dungeon_picker(v,DUNGEONS,'dungeon')+
        f'<nav class="dungeon-jumps" aria-label="{t("Choose a dungeon", "던전 선택")}">{index}</nav>'+
        v.section('dungeon-plans', ('The reward and the fight, together', '보상과 공략을 함께 보기'), ('Choose the matching difficulty; the boss notes are not a verified Global replay.', '참여할 난이도에 맞춰 보세요. 한국 보스 설명을 글로벌 실측 공략으로 표시하지 않습니다.'),cards)+
        v.section('dungeon-after', ('After the clear', '클리어한 뒤 무엇을 할까?'), ('Turn the drop into the next upgrade before choosing another run.', '보상 사용처를 정한 뒤 다음 던전을 고르세요.'),after)+v.sources(keys+['gear','kinah']))


def kinah_guide(v):
    t=v.t
    update=v.cards([
        (('NA only · RMT enforcement update · December 24, 2026 (PST)', '북미 전용 · RMT 후속 공지 · 2026년 12월 24일(PST)'),
         ('NC confirms that accounts with negative Kina were excluded from Season 1 ranking rewards. Negative Kina penalties are being applied more frequently. Repeated RMT can lead to suspension or a permanent ban. Clearing the balance does not erase past RMT activity or shorten a separate suspension or ban.', 'NC는 마이너스 키나 계정이 시즌 1 순위 보상에서 제외됐다고 확인했습니다. 마이너스 키나 조치는 더 자주 진행됩니다. 현금거래를 반복하면 이용정지나 영구 이용제한을 받을 수 있습니다. 잔액을 해소해도 현금거래 이력이 지워지거나 별도 제재 기간이 줄어들지 않습니다.')),
        (('Abyss and Arena access · still in development', '어비스·투기장 입장 제한 · 개발 중'),
         ('NC has not announced a start date for the planned block on Abyss and Arena entry until the negative balance is cleared. Keep the current route and check any account-specific notice or current in-game entry message. The ranking-reward announcement applies to Season 1; the notice does not establish a rule for later seasons.', '마이너스 잔액을 해소할 때까지 어비스·투기장 입장을 막는 기능은 아직 시행일이 발표되지 않았습니다. 기존 동선을 유지하고 계정별 안내나 현재 인게임 입장 메시지를 확인하세요. 보상 제외 확인은 시즌 1에 한정되며, 이후 시즌 규칙은 이 공지로 확인할 수 없습니다.')),
        (('Official enforcement · KR only · November 27, 2026', '공식 조치 · 한국 전용 · 2026년 11월 27일'),
         ('NC announced sequential Kina recovery scheduled after 11:00 KST for 60 accounts confirmed in prohibited real-money-trading activity, including unclear-origin currency trades. If the amount to recover is larger than the account’s held Kina, the difference is shown as a negative balance. Affected accounts receive an in-game mail, may be temporarily unable to play during the action, and can appeal within 15 days of notice.', 'NC는 출처 불명 재화 거래 등 현금거래 관련 행위가 확인된 60개 계정의 키나를 11월 27일 11:00 KST 이후 순차 회수할 예정이라고 공지했습니다. 회수액이 보유 키나보다 크면 차액이 마이너스 잔액으로 표시됩니다. 대상 계정은 게임 내 우편을 받고 조치 중 일시적으로 접속이 제한될 수 있으며, 통지 후 15일 이내 이의 신청할 수 있습니다.')),
        (('KR recovery · direct checks pending', '한국 회수 · 직접 확인 대기'),
         ('This is a targeted enforcement action, not a new tax, ordinary earning cap or rule for every account. The notice does not publish each recovered amount, calculation period, bound/unbound debit order, negative-balance recovery sources, affected feature behavior or completion timing. Verify the individual mail, wallet display, restricted actions, eligible earnings and restoration to zero before changing a KR account plan. Do not apply this KR notice to NA.', '이는 특정 위반 계정 대상 조치이며 일반 세금·평상시 획득 한도·전체 계정 규칙이 아닙니다. 공지는 계정별 회수액·산정 기간·각인/비각인 차감 순서·마이너스 잔액 회복 수단·기능별 동작·완료 시점을 공개하지 않았습니다. 한국 계정 동선을 바꾸기 전 개별 우편·지갑 표시·제한 기능·인정 수입·0 이상 회복을 확인하세요. 이 한국 공지를 북미에 적용하지 않습니다.')),
        (('Official change · NA only · November 18, 2026', '공식 변경 · 북미 전용 · 2026년 11월 18일'),
         ('All field-monster Kina rewards become Bound Kina. The daily 1,000,000 Kina acquisition limit likewise changes to Bound Kina; this is an acquisition ceiling, not a guaranteed payout. Do not count direct field-monster currency as Market purchasing funds. This NA notice does not establish KR rules.', '모든 필드 몬스터의 키나 보상이 귀속 키나로 바뀝니다. 일일 1,000,000 키나 획득 한도도 귀속 키나로 변경됩니다. 이는 획득 상한이며 보장 수입이 아닙니다. 필드 몬스터가 직접 지급하는 키나는 거래소 구매 자금으로 계산하지 마세요. 이 북미 공지를 한국 서버 규칙으로 적용하지 않습니다.')),
        (('Still requires in-game checks', '인게임 확인이 필요한 내용'),
         ('The notice does not specify account versus character scope, reset time, HUD counter behavior, whether duties/dungeons/quests share this cap, or what happens to other loot at the cap. It does not enumerate enhancement costs accepting Bound Kina or the debit priority. Check the NA reward counter and payment preview before budgeting; no live test is claimed here.', '공지는 계정·캐릭터별 적용 범위, 초기화 시각, HUD 계수 방식, 사명·던전·퀘스트와의 한도 합산 여부, 한도 도달 후 다른 전리품 처리를 명시하지 않습니다. 귀속 키나를 받는 강화 비용 목록과 차감 우선순위도 제시하지 않습니다. 북미 보상 카운터와 결제 미리보기로 확인한 뒤 예산을 정하세요. 여기서는 직접 플레이 검증을 주장하지 않습니다.')),
        (('Official system · NA only · November 25, 2026', '공식 시스템 · 북미 전용 · 2026년 11월 25일'),
         ('After maintenance, Membership users can use a World Market and World Exchange to trade across servers within the same faction and region. The existing Server Market and Server Exchange stay available. World sales have a 20% tax, with separate daily sale-listing limits of 10 for the World Market and 10 for the World Exchange (Quna).', '점검 후 멤버십 이용자는 같은 진영·지역의 다른 서버 이용자와 월드 마켓·월드 거래소에서 거래할 수 있습니다. 기존 서버 마켓·서버 거래소는 유지됩니다. 월드 판매에는 20% 세금이 적용되고 일일 판매 등록은 월드 마켓 10회·월드 거래소(큐나) 10회로 각각 제한됩니다.')),
        (('World trading · direct checks pending', '월드 거래 · 직접 확인 대기'),
         ('The announcement does not state whether each listing limit is per account or character, when it resets, or how cancelled/expired listings count. Verify the post-maintenance menu, Membership gate, same-faction/region scope, displayed tax and settlement, and both counters before changing a farming budget. The 20% figure is for World sales; do not apply it to the retained Server markets without separate evidence.', '공지는 판매 등록 한도가 계정·캐릭터 중 어느 범위인지, 초기화 시각, 취소·만료 등록의 집계 방식을 밝히지 않았습니다. 점검 후 메뉴, 멤버십 조건, 같은 진영·지역 범위, 표시 세금·정산액, 두 카운터를 확인한 뒤 파밍 예산을 바꾸세요. 20%는 월드 판매 수치이므로 별도 근거 없이 유지되는 서버 마켓에 적용하지 않습니다.')),
    ])+v.cite('kinah-na-rmt-followup','kinah-na-rmt','kinah-kr-recovery','kinah-na-patch','kinah-na-world-market')+v.a(KINAH_PATCH_REVIEW,t('Read the NA patch summary', '북미 패치 요약 보기'),'progress-action')
    money=growthvisuals.wallet(v)+v.cite('kinah')
    rows=[
        (('Duty Missions', '사명'), ('50,000 bound each · 5 completed = 250,000', '1회 귀속 5만 · 5회 완료 시 25만'), ('Daily allowance', '일일 횟수'), 'routines/#routine-duties'),
        (("Crobakhi’s Secret Depository", '크로파킨 비밀 보관소'), ('Up to 300,000 bound at 10,000 score', '1만 점 달성 시 최대 귀속 30만'), ('Shared Daily Dungeon pool; not a separate daily allowance', '일일 던전 3종 공통 횟수 사용'), 'routines/#daily-choice-kinah'),
        (('Uncleared Sealed Dungeons', '아직 안 깬 봉인 던전'), ('15,000 bound in the cited clear rewards', '참고 보상표의 클리어 보상 귀속 1만 5천'), ('First-clear route; not an unlimited repeat farm', '미완료 던전 순회 · 무한 반복 수입 아님'), 'maps/?type=sealed_dungeon'),
        (('Unfinished story / District quests', '남은 스토리·지역 퀘스트'), ('Bound Kinah plus the quest’s growth rewards', '귀속 키나와 해당 퀘스트의 성장 보상'), ('One-time progression', '캐릭터별 일회성 성장'), 'endgame/#after-story'),
    ]
    table=''.join(f'<tr><th scope="row">{v.p(name)}</th><td data-label="{t("Payout", "보상")}">{v.p(reward)}</td><td data-label="{t("Repeat / route", "주기·동선")}">{v.p(cadence)}<br>{v.a(url,t("Open route", "공략으로 이동"))}</td></tr>' for name,reward,cadence,url in rows)
    fixed=f'<div class="progress-table"><table><thead><tr><th>{t("Activity", "할 일")}</th><th>{t("Bound Kinah", "귀속 키나 보상")}</th><th>{t("Repeat and route", "반복 여부·동선")}</th></tr></thead><tbody>{table}</tbody></table></div><p class="progress-note">'+t('Planning example: five 50,000-Kinah duties plus one 10,000-score depository clear = 550,000 bound Kinah, before any costs. This assumes all five duties and an available shared entry; it is not an hourly income or a guaranteed Daily Dungeon result.', '계획 예시: 5만 키나 사명 5회 + 보관소 1만 점 1회 = 비용 차감 전 귀속 키나 55만. 사명 5회 완료·공통 입장 횟수·1만 점을 전제로 한 계산이며 시간당 수입이나 무조건 받는 보상이 아닙니다.')+' '+t('These October reward references were not revalidated in game on November 18. Do not add 1,000,000 field Kinah to this example as a guaranteed daily total; overlap with other reward counters remains unverified.', '이 10월 보상 자료는 11월 18일 인게임에서 재검증하지 않았습니다. 필드 키나 100만을 더해 하루 보장 총액으로 안내하지 마세요. 다른 보상 카운터와의 중복 여부는 검증 대기입니다.')+'</p>'+v.cite('kinah','duties','depository')
    market='<p class="progress-note">'+t('The field-currency change does not announce that all material-sale routes are removed. Keep the routes below conditional on the exact item being tradable and the sale settling. Bound variants, including the bound Wrathful materials listed for Ludra, are not sale stock.', '이번 필드 화폐 변경은 재료 판매 경로 전체의 폐지를 공지한 것이 아닙니다. 아래 경로는 해당 아이템의 거래 가능 여부와 실제 판매 정산을 조건으로 유지합니다. 루드라에 명시된 귀속 격노 재료 등 귀속 변형은 판매용 재고에 넣지 마세요.')+'</p><p class="progress-note">'+t('From November 25 after maintenance, eligible NA Membership users can compare the retained Server Market with the new World Market. For a World sale, budget from the official 20% sales tax and the displayed settlement amount. The daily World sale counters are limited separately to 10 Market listings and 10 Exchange (Quna) listings; these are listing limits, not promised sales.', '11월 25일 점검 후 북미 멤버십 이용자는 유지되는 서버 마켓과 새 월드 마켓을 비교할 수 있습니다. 월드 판매는 공식 20% 판매 세금과 화면에 표시되는 정산액을 기준으로 예산을 잡으세요. 월드 판매 카운터는 마켓 10회·거래소(큐나) 10회로 각각 제한되며, 판매 등록 한도이지 판매 성사를 보장하는 수치가 아닙니다.')+'</p>'+v.cards([
        (('Dungeon crafting materials', '정복 던전 제작 재료'),
         ('Wrathful Mind: the six classic dungeons. Wrathful Will: Urugugu/Vakron and the higher pair. Wrathful Ego: Fire Temple/Ferocious Horn. These feed Dragon Lord crafting; sell only tradable surplus.', 'Wrathful Mind는 기본 6종, Wrathful Will은 우루구구·바크론 이상, Wrathful Ego는 불의 신전·사나운 뿔에서 노립니다. 용제 제작용 재료이며 남는 거래 가능분을 판매합니다.')),
        (('Gather along a useful route', '기존 동선에서 채집'),
         ('Compare ore, wood and Odyle listings before taking a detour. A gathered material kept for your own recipe saves a purchase; only a completed sale creates income.', '이동 동선의 광석·목재·오드 시세를 비교합니다. 직접 제작에 쓴 채집물은 구매 비용을 아끼는 것이고, 실제 판매가 성사된 것만 수입입니다.')),
        (('Price a craft from its inputs', '제작은 재료값부터 계산'),
         ('For example, Ruby Powder and Yggdrasil Paper are processed tradable inputs. Compare selling the raw material with processing it; include purchased ingredients and displayed selling fees.', 'Ruby Powder·Yggdrasil Paper 같은 가공 재료는 원재료 그대로 판매할 때와 비교합니다. 구입 재료값과 화면에 표시되는 판매 수수료를 함께 계산하세요.')),
    ])+'<div class="kinah-formula"><strong>'+t('Net proceeds = completed sale − materials bought − displayed selling costs', '순수입 = 실제 판매대금 − 구매한 재료값 − 화면에 표시된 판매 비용')+'</strong><p>'+t('World sales use the announced 20% tax. No live prices or measured Kinah-per-hour are available here. Test a small batch before spending your enhancement budget on stock.', '월드 판매는 공지된 20% 세금을 사용합니다. 현재 시세·시간당 수급량을 측정한 자료는 없습니다. 소량이 팔리는지 확인한 뒤 물량을 늘려 강화 예산까지 재고에 묶이지 않게 하세요.')+'</p></div>'+v.cite('kinah','kinah-na-world-market')
    choices=v.cards([
        (('Need stones and Kinah', '강화석과 키나가 함께 부족'),
         ('Finish duties for Kinah; choose Bio-Research Base for stones. For NA, direct field-monster currency is now bound: budget it for enhancement only where the payment preview accepts it, not for Market purchases.', '사명으로 키나를 모으고 데바 생체연구기지에서 강화석을 받습니다. 북미 필드 몬스터의 직접 키나 보상은 이제 귀속입니다. 결제 미리보기에서 허용하는 강화 비용에만 반영하고 거래소 구매 자금과 구분하세요.')),
        (('Have stones; lack enhancement money', '강화석은 있는데 키나가 부족'),
         ('Use an available Daily Dungeon entry on the depository. Add unfinished field rewards before paying to redraw more tasks.', '일일 던전의 남은 횟수를 비밀 보관소에 사용합니다. 미완료 필드 보상도 챙긴 뒤 추가 비용이 드는 선택을 판단하세요.')),
        (('Saving for a Market purchase', '거래소 장비를 사고 싶은 경우'),
         ('Set the target purchase price and use completed sales of tradable surplus to build Market funds. Direct NA field-monster Kinah does not fill that budget. Reserve bound funds for costs that accept them; skip analysis rerolls that delay the purchase.', '목표 구매가를 정하고 남는 거래 가능 재료의 실제 판매대금으로 거래소 자금을 만듭니다. 북미 필드 몬스터의 직접 키나 보상은 이 예산을 채우지 못합니다. 귀속분은 사용 가능한 비용에 남겨두고 구매 시점을 늦추는 펫 재분석은 뒤로 미루세요.')),
    ])+v.a(ROOT+'gear-targets/#gear-investment',t('Choose an enhancement stopping point', '장비 강화 투자선 정하기'),'progress-action')+v.a(ROOT+'pet-growth/#pet-spending',t('Plan pet analysis spending', '펫 분석 비용 계획'),'progress-action')
    return (
        '<aside class="progress-callout" id="kinah-na-update" data-kinah-na-update>'+update+'</aside>'+
        '<div id="kinah-types">'+money+'</div>'+
        v.section('kinah-fixed', ('Reliable reward routes', '정해진 보상부터 모으기'), ('Global reward references reviewed 2026-10-12; score and completion conditions still apply.', '2026.10.12 검토한 글로벌 보상 참고입니다. 점수·완료·입장 조건을 함께 봅니다.'),fixed)+
        v.section('kinah-market', ('What can become Market money?', '무엇을 팔아 거래소 자금을 만들까?'), ('The drop matters only if that particular item can be traded and someone buys it.', '해당 아이템이 거래 가능하고 실제 구매자가 있어야 판매 수입이 됩니다.'),market)+
        v.section('kinah-plan', ('Choose today’s money route', '오늘 할 일과 사용처 정하기'), ('A short route works best when it funds one named upgrade.', '다음 성장 목표 하나에 필요한 돈과 재료를 모으는 순서입니다.'),choices)+v.sources(['kinah-na-rmt-followup','kinah-na-rmt','kinah-kr-recovery','kinah-na-patch','kinah-na-world-market','kinah','duties','depository'],KINAH_REVIEWED))


def ludra_entry(v):
    t=v.t
    return '<aside class="progress-callout" data-ludra-entry><strong>'+t('NA Ludra · November 18, 2026', '북미 루드라 · 2026년 11월 18일')+'</strong><p>'+t('Easy and Normal require item level 2,800; Hard requires 3,000. Easy has a two-hour limit, Normal-mode HP, easier mechanics and unlimited personal revives. All three difficulties use a 15% combined Ludra gear rate; exact pattern changes remain unverified.', '쉬움·일반은 아이템 레벨 2,800, 어려움은 3,000이 필요합니다. 쉬움은 2시간·일반과 같은 HP·완화된 기믹·개인 부활 무제한이며 세 난도의 루드라 장비 합산 확률은 15%입니다. 정확한 패턴 변경은 직접 검증 대기입니다.')+'</p>'+v.a(LUDRA_PATCH_REVIEW,t('NA November 18 patch summary', '북미 11월 18일 패치 요약'),'progress-action')+v.a(ROOT+'endgame-crafts/#craft-na-ludra',t('Rewards / verify in game', '보상 / 인게임 확인'),'progress-action')+'<a href="'+LUDRA_PATCH+'" target="_blank" rel="noopener noreferrer">'+t('NC · official NA patch', 'NC · 북미 공식 패치')+' ↗</a></aside>'


def render(slug, lang, base):
    v=View(lang,base);t=v.t
    renderers={'pet-growth':pet_guide, 'gear-targets':gear_guide, 'dungeon-rewards':dungeon_guide, 'kinah-farming':kinah_guide}
    nav=''.join(f'<a href="{v.r}{ROOT}{s}/"'+(' aria-current="page"' if s==slug else '')+f'><span>0{i}</span>{v.p(title)}</a>' for i,(s,title,_) in enumerate(GUIDES,1))
    sections=''.join(f'<a href="#{id}">{v.p(title)}</a>' for id,title in SECTION_NAV[slug])
    following=next((g for i,g in enumerate(GUIDES) if i>0 and GUIDES[i-1][0]==slug),None)
    next_link=v.a(ROOT+following[0]+'/',t('Next: ','다음: ')+v.p(following[1])) if following else ''
    body=guidebrowse.growth_reader(slug,renderers[slug](v),lang)
    if slug in ('gear-targets','dungeon-rewards'):
        body=ludra_entry(v)+body
    return f'<div class="progress-guide" data-progression-guide="{slug}"><details class="reader-series"><summary>{t("Other growth guides", "다른 성장 공략")}</summary><nav class="progress-series" aria-label="{t("Growth guide series", "성장 공략 순서")}">{nav}</nav></details>{body}<div class="progress-footer">{next_link}{v.a("routines/",t("Daily & weekly rewards", "일일·주간 숙제"))}{v.a("endgame/#after-story",t("Post-story growth route", "스토리 이후 성장 순서"))}</div></div>'



def search_entries(lang, base):
    k=lang=='ko';prefix=('ko/' if k else '')+ROOT
    entries=[dict(lang=lang,path=prefix+slug+'/',title=title[k],description=desc[k],category=('Growth guides','성장 상세 공략')[k],keywords=' '.join(title+desc)) for slug,title,desc in GUIDES]
    for faction,id,pet,family,place,monster in PET_ROUTES:
        entries.append(dict(lang=lang,path=prefix+'pet-growth/',anchor='pet-'+id,title=pet[k],description=place[k]+' · '+monster[k],category=('Pet souls','펫 영혼')[k],keywords=' '.join(pet+place+monster)+' '+family+' '+faction+' 펫작 이해도 영혼 pet souls'))
    for d in DUNGEONS:
        b=d['encounter']
        entries.append(dict(lang=lang,path=prefix+'dungeon-rewards/',anchor='dungeon-'+b['slug'],title=b['dungeon'][k]+(' rewards',' 보상')[k],description=d['loot'][k],category=('Dungeon rewards','던전 보상')[k],keywords=' '.join(b['name']+b['dungeon']+d['loot'])+' '+d['example']+' '+str(d['gate'])+' '+str(d['tier'])))
    return entries
