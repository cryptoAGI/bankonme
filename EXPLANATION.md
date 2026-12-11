# Explanation: the bankonme collection, read from its timestamps

> *bankon.me — privacy, integrity and security for your personal banking information*
>
> Source: [github.com/bankonme](https://github.com/bankonme) · Site: [bankon.me (archived 2021-11-30)](https://web.archive.org/web/20211130152831/http://bankon.me/) · [bankon.pythai.net](https://bankon.pythai.net) ·
> Map: [REPOMAP.md](REPOMAP.md) · Back to [README](README.md)

`github.com/bankonme` holds 452 public repositories. Most are forks, and a fork
on its own says little. As a collection with timestamps, though, they show what
one project studied, in what order and when. This document reads that record.

All dates are UTC, taken from the GitHub API on 2026-12-11
([data/github-api-repos.json](data/github-api-repos.json)).

---

## 1. The mission

bankonme started in 2014 with one goal: **solve digital payments without giving
up the privacy, integrity and security of personal banking information.** That
sentence is still the organization's description on GitHub.

The first domain, bankon.me, was held until 2025 and now belongs to an unrelated
site; it survives only in the [Internet Archive (2021-11-30)](https://web.archive.org/web/20211130152831/http://bankon.me/).
The project's home today is [bankon.pythai.net](https://bankon.pythai.net), as
[bankonOS](https://github.com/cryptoAGI/bankonOS).

The GitHub organization was the working library behind that goal. The
repositories are the projects bankonme had to understand to build a
privacy-first payments environment: money (Bitcoin and its alternatives),
custody (wallets and hardware), payment acceptance (merchant gateways),
communications (Tor, encrypted messaging) and a trustworthy operating system
to run it all.

## 2. The connection to bankonmeOS

**bankonmeOS** was founded in October 2014. It was a series of Linux builds
with a MATE desktop, named alphabetically after philosophers and thinkers:
**Aristotle, Babbage, Chomsky, Descartes, Epicurus, Freud**. They were built
from source with installer scripts (`bankonme.mag`) and were never published.

The GitHub collection is their source library, and the overlap is direct:

- The **Descartes** build compiled Bitcoin, Dash, Litecoin, Namecoin, Zcash,
  Bytecoin, Bitsquare and Armory from source. These projects, or their
  forerunners, are forked here: [bitcoin](https://github.com/bankonme/bitcoin),
  [darkcoin](https://github.com/bankonme/darkcoin) (Dash's earlier name),
  [litecoin-wallet](https://github.com/bankonme/litecoin-wallet),
  [namecoin](https://github.com/bankonme/namecoin),
  [zcash](https://github.com/bankonme/zcash),
  [cryptonote](https://github.com/bankonme/cryptonote) (the Bytecoin
  reference code), [bitsquare](https://github.com/bankonme/bitsquare) and
  [BitcoinArmory](https://github.com/bankonme/BitcoinArmory).
- The live-OS tooling in the build folders is also forked here:
  [Broth](https://github.com/bankonme/Broth),
  [hacker-laptop](https://github.com/bankonme/hacker-laptop),
  [cust-live-deb](https://github.com/bankonme/cust-live-deb) and
  [debian-live-with-luks](https://github.com/bankonme/debian-live-with-luks).
- bankonme's own [privcoin](https://github.com/bankonme/privcoin) ("a
  debian-live based linux distribution to do bitcoin transactions") and
  [aplud](https://github.com/bankonme/aplud) ("Automatic Persistent Live USB
  Debian") show the same idea: a secure, bootable OS for handling money.

## 3. Four phases

### Phase I · April–December 2014 · foundations (128 repos)

| Date | What arrived |
|---|---|
| **2014-04-15** | Organization created at 16:51; four minutes later, its first repository, [bitcoinz](https://github.com/bankonme/bitcoinz): "ongoing research and development into bitcoin software" |
| 2014-04 | Bitcoin core, miners, first payment APIs |
| 2014-05-13 | 12 BitPay merchant plugins in one day: osCommerce, OpenCart, Zen Cart, Ecwid, WP e-Commerce |
| 2014-07 | Altcoins (Darkcoin, Dogecoin, Devcoin, Digitalcoin, Goldcoin, Potcoin, Terracoin), Google Wallet samples, SecureDrop, RedPhone, and own [cold-storage](https://github.com/bankonme/cold-storage) |
| 2014-09-14 | Own [razrbit-sdk](https://github.com/bankonme/razrbit-sdk-javascript) integrations (JavaScript, PHP, Ruby, Android) |
| 2014-09-26 | 13 GoCoin payment SDKs, five of them bankonme originals |
| **2014-10-18** | **The whole TREZOR hardware-wallet stack in one day** (25 repos), the month bankonmeOS was founded |
| 2014-11 | More mining and payment gateways |

### Phase II · January–July 2015 · wallets, identity and merchants (104 repos)

| Date | What arrived |
|---|---|
| 2015-02 | The Blockchain.info wallet family: web, Chrome, Firefox, iPhone, OS X and Android, plus Electrum server |
| 2015-03 | Mining pools and miners |
| 2015-04-14 | [.github.io](https://github.com/bankonme/.github.io) created for a bankonme home page; nothing was ever committed to it |
| 2015-05-11 | Blockchain naming: own [blockchain-resolver](https://github.com/bankonme/blockchain-resolver), [wns-api-server](https://github.com/bankonme/wns-api-server) and [wns-resolver](https://github.com/bankonme/wns-resolver); Namecoin arrived the same month |
| 2015-06-22 | 27 repos in one day: GoCoin, Coinbase, WordPress and e-commerce Bitcoin gateways |
| 2015-07-31 | Bitcore, Copay and the Bitcore wallet service: BitPay's multisig stack |

### Phase III · August–December 2015 · the great gathering (184 repos)

The busiest stretch in the collection: 174 repositories, more than a third of the whole, in August and September alone.

| Date | What arrived |
|---|---|
| **2015-08-24** | **94 repositories in one day**: the rest of the Bitcore modules, Tor, I2P, cjdns, encrypted messaging, Tails, Whonix, LUKS and the Debian-live builders. Own [privcoin](https://github.com/bankonme/privcoin) and [aplud](https://github.com/bankonme/aplud) are dated the same day |
| 2015-08-27 | 45 repositories, 33 of them Ripple: rippled, ripple-lib, vault and charting tools, plus own [rippled-peers-api](https://github.com/bankonme/rippled-peers-api) |
| 2015-09-20 | Exchanges, pools and anonymity research: Peatio, Buttercoin, Coinffeine, Intersango, BitWasp, CoiniumServ, MPOS, Zerocash, libzerocoin |
| 2015-10 to 12 | 10 more: privacy tools, Namecoin and payment APIs |

### Phase IV · 2016–2022 · the long tail (36 repos)

Occasional additions that track where the field went next:
[usbarmory](https://github.com/bankonme/usbarmory) (2016),
[bitcoin-abc](https://github.com/bankonme/bitcoin-abc) (August 2017, the Bitcoin Cash split),
[monero-gui](https://github.com/bankonme/monero-gui) (2018),
[lnwallet-atom](https://github.com/bankonme/lnwallet-atom) (Lightning, 2018),
[zksync](https://github.com/bankonme/zksync) and [yagna](https://github.com/bankonme/yagna) (2021), and finally
[quorum](https://github.com/bankonme/quorum), permissioned Ethereum, on **2022-09-04**: the last repository added.

## 4. Frozen

Nothing has been added since **2022-09-04**. The collection is frozen, and this
map records it as it stood on **2026-12-11**:

- **92% was gathered in 2014–2015** (416 of 452 repositories).
- **23 repositories are bankonme's own work.** They are listed in
  [REPOMAP.md › Original repositories](REPOMAP.md#original-repositories).
- **58 forks have outlived their upstream.** The project they copied is gone
  from GitHub, so these may be the last public copies. They are listed in
  [REPOMAP.md › Forks that outlived their upstream](REPOMAP.md#forks-that-outlived-their-upstream).
- **One fork is blocked by GitHub.** [cgminer-binaries](REPOMAP.md#blocked-by-github)
  (forked 2014-07-25) has been blocked under GitHub's terms of service since
  2016-03-07. It still counts among the 452, but no one can open it.
- **Push dates older than 2014** (back to 2010) are inherited: a fork keeps
  the history of the project it copied. Creation dates are when bankonme took
  each copy.

The map does not follow later changes to `github.com/bankonme`. To check it
against the source or rebuild it, use the raw API data in [data/](data/) and
`python3 build_repomap.py .`

## 5. How to read the map

- **Repository** links to the bankonme copy; **Forked from** links to the
  original project, so every entry points both ways.
- Categories come from keyword rules corrected by hand. The overrides are at
  the top of [build_repomap.py](build_repomap.py).
- For sorting and filtering, use [bankonme-repomap.csv](bankonme-repomap.csv)
  or the searchable page in [site/](site/index.html).

---

[↑ Back to README](README.md) · [Repository map](REPOMAP.md) · [github.com/bankonme](https://github.com/bankonme) · [bankon.me (archived 2021-11-30)](https://web.archive.org/web/20211130152831/http://bankon.me/) · [bankon.pythai.net](https://bankon.pythai.net)
