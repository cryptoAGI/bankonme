import json,csv,re,sys
d=json.load(open(sys.argv[1]+'/data/github-api-repos.json'))
par={}
for l in open(sys.argv[1]+'/data/fork-parents.tsv'):
    n,p,s=l.rstrip('\n').split('\t'); par[n]=p
# Forks of a copy that is gone, traced to the original project that remains (GitHub REST "source", read 2026-12-12)
via={}
for l in open(sys.argv[1]+'/data/fork-origins.tsv'):
    n,gone_copy,root,s=l.rstrip('\n').split('\t'); par[n]=root; via[n]=gone_copy
CATS=[
("Ripple / XRP Ledger",r"ripple|xrp|blobvault|validator|market-maker"),
("Trezor / KeepKey / Hardware Wallets",r"trezor|keepkey|udev-rules|cython-hidapi|usbarmory|webwallet"),
("Blockchain.info / My-Wallet",r"my-wallet|blockchain\.info|receive_payment|service-my-wallet|sharedcoin|api-v1-client"),
("Bitcore / Copay / Insight (BitPay stack)",r"bitcore|copay|insight|bitauth|coretools|chainlib|bitcoind\.js|bitcoind-rpc|multipaper"),
("BitPay, GoCoin, Coinbase, Coinkite & Payment APIs",r"bitpay|gocoin|coinbase|coinkite|razrbit|stripe|cryptocap|biteasy|coincap|nodejs-client|php-client|zencart|oscommerce|opencart|ecwid|offsite_payments|walletobjects|instantbuy|digitalgoods|shapeshift|shifty|styles-bootstrap|wns-|blockchain-api|codesamples"),
("WordPress / eCommerce Bitcoin Plugins",r"wordpress|wp-|paid-memberships|bbpress|give$|payment-gateway|super-stripe|crowdfunding|selfstarter|freedomsponsors|crowdsourcing|walletscript"),
("Mining: Miners, Pools & Stratum",r"miner|mining|pool|stratum|cgminer|bfg|sgminer|poclbm|p2pool|mpos|neoscrypt|xgminer|dust-cleaner|minerd|blockchain-known"),
("Live Linux / Secure OS Builds",r"live|debian|deb$|broth|luks|tails|whonix|unetbootin|bitsafe|hacker-laptop|privcoin|aplud|niix|torouter|raspbian|linuxdeploy|zulucrypt|tomb|usbkill|compiz|razor|gnome|zenity|thermal|zfs|linux$|unix-history|pbi"),
("Privacy, Tor, Anonymity & Encrypted Comms",r"(^|[-._])tor([-._2]|$)|torstatus|onion|i2p|cjdns|meshbox|hyperboria|docs-1|cryptocat|subrosa|secure-chat|redphone|jitsi|tutanota|securedrop|bitmask|privacytools|dnscrypt|convergence|hack\.chat|unindexed|gpg|pgp|openssh|openssl|letsencrypt|password-manager|paper_otp|rng-test|tuf|visiprint|foxtrot|urs$|javascript-crypto"),
("Exchanges & Marketplaces",r"exchange|peatio|wlox|buttercoin|intersango|bitsquare|coinffeine|flyptox|openbazaar|bitwasp|btce|bitexchange|yagna"),
("Namecoin & Blockchain DNS / Identity",r"namecoin|nmcontrol|dyname|wiki$|blockchain-id|blockchain-resolver|bitid"),
("Bitcoin Wallets",r"wallet|electrum|multibit|armory|breadwallet|coinpunk|btcreceive|darkwallet|bitaddress|paper|cold-storage|keyhunter|wally"),
("Bitcoin Core, Libraries & Tools",r"bitcoin|btc|bip39|mnemonic|pycoin|sx$|gitian|test-scripts|bitlisten|kryptoradio|coinjoin|cosign|phactor|reading-list|ccss|wallet-ratings"),
("Altcoins, Privacy Coins & Other Chains",r"coin|monero|bitmonero|cryptonote|zcash|zerocash|zerocoin|darkcoin|dash|stealth|maxcoin|worldcoin|vericoin|sexcoin|dogecoin|feathercoin|terracoin|speedcoin|osc$|latium|mue-src|monetaryunit|cryptocurrency$|faucet|electrum-dash|bitcoin-abc|zksync|quorum|mist|lnwallet"),
]
OV={"cold-storage":"Bitcoin Wallets","cryptonote-generator":"Altcoins, Privacy Coins & Other Chains","monero-wallet-generator":"Altcoins, Privacy Coins & Other Chains",
"git":"General Dev Tools & Frameworks","gui2py":"General Dev Tools & Frameworks","motion":"General Dev Tools & Frameworks","node-torrent":"General Dev Tools & Frameworks",
"PHit":"General Dev Tools & Frameworks","php-svn-helpers":"General Dev Tools & Frameworks","openbazaar-connector":"Exchanges & Marketplaces","kryptoradio":"Bitcoin Core, Libraries & Tools",
"phactor":"Bitcoin Core, Libraries & Tools","real-time-stocks":"General Dev Tools & Frameworks","Websocket-Server":"General Dev Tools & Frameworks","aptly":"Live Linux / Secure OS Builds",
"CoiniumServ":"Mining: Miners, Pools & Stratum","coinjoin.js":"Bitcoin Core, Libraries & Tools","coinpunk":"Bitcoin Wallets","coinomi-android":"Bitcoin Wallets",
"pycoin":"Bitcoin Core, Libraries & Tools","node-bitcoincharts":"Bitcoin Core, Libraries & Tools","EasyBitcoin-PHP":"Bitcoin Core, Libraries & Tools","coinwidget.com":"Bitcoin Core, Libraries & Tools",
"masterchain-world":"Bitcoin Wallets","Moneychanger":"Bitcoin Wallets","opentxs":"Bitcoin Core, Libraries & Tools","openclerk":"Bitcoin Core, Libraries & Tools","Autotip":"Bitcoin Core, Libraries & Tools",
"BitPenny-Client":"Mining: Miners, Pools & Stratum","stealth.js":"Bitcoin Core, Libraries & Tools","lnwallet-atom":"Bitcoin Wallets",".github.io":"bankonme Home"}
BLOCKED={'cgminer-binaries':'blocked by GitHub (terms of service) since 2016-03-07'}
def cat(n,desc):
    if n in OV: return OV[n]
    s=n.lower()
    for c,rx in CATS:
        if re.search(rx,s): return c
    for c,rx in CATS:
        if c!='Privacy, Tor, Anonymity & Encrypted Comms' and re.search(rx,(desc or '').lower()): return c
    return "General Dev Tools & Frameworks"
rows=[]
for r in d:
    rows.append(dict(name=r['name'],category=cat(r['name'],r['description']),description=(r['description'] or '').strip().replace('|','\\|').replace('\n',' '),
      url=r['html_url'],fork='fork' if r['fork'] else 'original',upstream=par.get(r['name'],''),note=BLOCKED.get(r['name'],''),language=r['language'] or '',
      created=r['created_at'][:10],pushed=r['pushed_at'][:10],stars=r['stargazers_count']))
order=["bankonme Home"]+[c for c,_ in CATS]+["General Dev Tools & Frameworks"]
rows.sort(key=lambda x:(order.index(x['category']),x['name'].lower()))
with open(sys.argv[1]+'/bankonme-repomap.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
o=[]
o.append("# bankonme — Complete Repository Map\n")
o.append("> *bankon.me — privacy, integrity and security for your personal banking information*\n")
o.append("**Source:** [github.com/bankonme](https://github.com/bankonme) · **Site:** [bankon.me (archived 2021-11-30)](https://web.archive.org/web/20211130152831/http://bankon.me/) · [bankon.pythai.net](https://bankon.pythai.net)  ")
o.append("**This map:** [cryptoAGI/bankonme](https://github.com/cryptoAGI/bankonme) · [README](README.md) · [Explanation](EXPLANATION.md) · [CSV](bankonme-repomap.csv) · [Browsable site](site/index.html) · [Raw data](data/)\n")
orig=[x for x in rows if x['fork']=='original']
gone=[x for x in rows if x['fork']!='original' and not x['upstream'] and not x['note']]
blk=[x for x in rows if x['note']]
o.append(f"**{len(rows)} public repositories**: {len(orig)} original, {len(rows)-len(orig)} forks, of which {len(gone)} have lost their upstream, {len(via)} were forked from a copy that is gone but whose original project remains, and {len(blk)} is blocked by GitHub. Created 2014-04-15 (first repo) → 2022-09-04 (last repo); **frozen since**. Snapshot taken 2026-12-11.\n")
o.append("Every repository name links to its bankonme copy; every *Forked from* entry links to the upstream project, or to the original project when the copy it was forked from is gone.\n")
o.append("## Index\n")
o.append("| Category | Repos |\n|---|---:|")
for c in order:
    k=sum(1 for x in rows if x['category']==c)
    if k: o.append(f"| [{c}](#{re.sub(r'[^a-z0-9 -]','',c.lower()).replace(' ','-')}) | {k} |")
o.append("| [Original repositories](#original-repositories) | %d |" % len(orig))
o.append("| [Forks that outlived their upstream](#forks-that-outlived-their-upstream) | %d |" % len(gone))
o.append("\n## Original repositories\n")
o.append("bankonme's own repositories, not forked from anything.\n")
o.append("| Repository | Description | Language |\n|---|---|---|")
for x in sorted(orig,key=lambda x:x['name'].lower()):
    o.append(f"| [{x['name']}]({x['url']}) | {x['description'] or '—'} | {x['language'] or '—'} |")
o.append("\n[↑ Back to index](#index)\n")
o.append("\n## Forks that outlived their upstream\n")
o.append("The project these were forked from is no longer on GitHub, so the bankonme copy may be the last public one.\n")
o.append("| Repository | Description | Language | Created |\n|---|---|---|---|")
for x in sorted(gone,key=lambda x:x['name'].lower()):
    o.append(f"| [{x['name']}]({x['url']}) | {x['description'] or '—'} | {x['language'] or '—'} | {x['created']} |")
o.append("\n### Blocked by GitHub\n")
for x in blk:
    o.append(f"- [{x['name']}]({x['url']}): {x['description']}. Forked {x['created']}; {x['note']}. GitHub's REST API still counts it, GraphQL omits it, and it cannot be opened, so its upstream cannot be read.")
o.append("\n[↑ Back to index](#index)\n")
for c in order:
    sub=[x for x in rows if x['category']==c]
    if not sub: continue
    o.append(f"\n## {c}\n\n*{len(sub)} repositories*\n")
    o.append("| Repository | Description | Forked from | Lang | Created |\n|---|---|---|---|---|")
    for x in sub:
        up=f"[{x['upstream']}](https://github.com/{x['upstream']})"+(f" (via {via[x['name']]}, gone)" if x['name'] in via else '') if x['upstream'] else ('**original**' if x['fork']=='original' else (x['note'] if x['note'] else 'fork (upstream gone)'))
        o.append(f"| [{x['name']}]({x['url']}) | {x['description'] or '—'} | {up} | {x['language'] or '—'} | {x['created']} |")
    o.append("\n[↑ Back to index](#index)\n")
o.append("\n---\n\nMap of [github.com/bankonme](https://github.com/bankonme), kept at [github.com/cryptoAGI/bankonme](https://github.com/cryptoAGI/bankonme). Why the collection exists: [EXPLANATION.md](EXPLANATION.md).")
open(sys.argv[1]+'/REPOMAP.md','w').write('\n'.join(o)+'\n')
import collections;print(collections.Counter(x['category'] for x in rows).most_common())
