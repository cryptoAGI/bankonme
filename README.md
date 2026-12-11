# bankonme — repository map (frozen archive)

> **bankon.me — privacy, integrity and security for your personal banking information**
>
> Source organization: **https://github.com/bankonme** · Site: **http://bankon.me**

This repository is a complete map of every public repository in the
[`bankonme`](https://github.com/bankonme) GitHub organization: **452 repositories**,
each with its description, a direct link, the upstream project it was forked from,
its language and its creation date.

- **[REPOMAP.md](REPOMAP.md)**: the map, grouped into 15 categories
- **[bankonme-repomap.csv](bankonme-repomap.csv)**: the same data as a spreadsheet
- **[site/](site/)**: a browsable, searchable version (`index.html` + `repos.json`)
- **[data/](data/)**: the raw GitHub API snapshot the map was built from
- **[build_repomap.py](build_repomap.py)**: rebuilds the map offline: `python3 build_repomap.py .`

---

## What bankonme was

bankonme was founded in 2014 as a digital environment built around one mission:
**solving digital payments while protecting the privacy, integrity and security of
personal banking information.** The GitHub organization was its working library.
Its founder collected, forked and studied the code that mattered to that mission
while the field was taking shape, and built on it.

Read as a whole, the collection is a snapshot of the open-source cryptocurrency
world of 2014–2015, the period when the main components of today's digital-money
stack were first written:

| Area | Repos | What it holds |
|---|---:|---|
| Payment APIs & merchant gateways | 55 | BitPay, GoCoin, Coinbase, Coinkite, Razrbit SDKs, shop plugins |
| Altcoins, privacy coins & other chains | 44 | Monero, CryptoNote, Zerocash/Zcash, Darkcoin/Dash, Ethereum (Mist, Quorum, zkSync) |
| Privacy, Tor & encrypted communications | 43 | Tor, I2P, cjdns/Hyperboria, OnionShare, Cryptocat, SecureDrop, OpenPGP |
| Mining | 41 | cgminer, bfgminer, sgminer, cpuminer, p2pool, stratum, MPOS |
| Bitcoin Core, libraries & tools | 39 | bitcoin, btcd, bitcoinjs-lib, pycoin, sx, gitian-builder |
| Live Linux / secure OS builds | 37 | Debian-live builders, Tails, Whonix, LUKS, privcoin, BitSafe |
| Ripple / XRP Ledger | 33 | rippled, ripple-lib, ripple-rest, vault and charting tools |
| Bitcoin wallets | 32 | Electrum, MultiBit, Armory, breadwallet, Mycelium, cold storage |
| Bitcore / Copay / Insight | 25 | BitPay's multisig wallet stack |
| Exchanges & marketplaces | 18 | Peatio, OpenBazaar, Bitsquare, Coinffeine, BitWasp |
| Hardware wallets | 15 | TREZOR, KeepKey |
| WordPress / e-commerce plugins | 14 | Bitcoin gateways for WordPress, WooCommerce, Paid Memberships Pro |
| Blockchain.info / My-Wallet | 13 | Blockchain.info wallets and APIs |
| Namecoin & blockchain DNS / identity | 8 | Namecoin, nmcontrol, BitID, blockchain-id |
| General dev tools & frameworks | 34 | Boost, Ionic, Gradle, FireFTP/FireSSH, and similar |

**23 repositories are bankonme's own** (not forks): among them `bitcoinz`
(the first repository, 2014-04-15), `cold-storage`, `super-stripe`, the
`razrbit-sdk-*` and `gocoin-*` integrations, `blockchain-resolver`,
`wns-api-server` / `wns-resolver`, `dust-cleaner`, `privcoin`, `aplud`,
`rippled-peers-api` and `crowdsourcing`.

**59 forks have outlived their upstream**: the original project has since been
deleted from GitHub, so the bankonme copy may be the last public one. They are
marked *deleted upstream* in the map.

## Timeline, from the timestamps

| Date (UTC) | Event |
|---|---|
| 2014-04-15 16:51 | `bankonme` organization created on GitHub |
| 2014-04-15 16:55 | First repository: `bitcoinz`, "ongoing research and development into bitcoin software" |
| 2014 | 128 repositories added: Bitcoin core, wallets, payment SDKs, Ripple |
| 2015 | **288 repositories added**, the peak year: privacy, mining, live-OS, exchanges |
| 2016 | 22 added |
| 2017–2019 | 10 added |
| 2021 | 3 added |
| 2022-09-04 | Last repository added: `quorum` (permissioned Ethereum) |
| 2022-09-04 → today | **No new activity: the collection is frozen** |
| 2026-12-11 | This map captured from the GitHub API |

92% of the collection (416 of 452) was gathered in 2014–2015. Push dates on
many forks are older than 2014 (back to 2010) because a fork keeps the history
of the project it copied.

## Frozen

The bankonme organization has been **frozen since September 2022**: nothing has
been added or changed since then. This repository records it as it stands.

- The map is a **point-in-time snapshot taken 2026-12-11**. It will not follow
  later changes to `github.com/bankonme`.
- `data/github-api-repos.json` and `data/fork-parents.tsv` are the unmodified
  API responses, so anyone can check the map against its source or rebuild it.
- Categories were assigned by keyword rules and corrected by hand; the
  overrides are listed at the top of `build_repomap.py`.

## Links

- bankonme on GitHub: https://github.com/bankonme
- bankon.me: http://bankon.me
- bankonme home repository: https://github.com/bankonme/.github.io
- This map: https://github.com/cryptoAGI/bankonme
