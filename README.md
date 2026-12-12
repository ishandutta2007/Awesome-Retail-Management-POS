# Awesome Retail Management & POS

![Banner](assets/banner.svg)

## Sector Overview & Market Dynamics

The **global retail management & POS market** is estimated at **$150–200B** (2024), growing at ~10–12% CAGR. The sector is **moderately concentrated** at the enterprise tier (Oracle, SAP, Manhattan, NCR dominate large chains) but **highly fragmented** in the SMB/mid-market where Shopify, Square, Lightspeed, Toast, and dozens of vertical specialists compete. No single vendor owns >15% of total addressable market, making it a healthy ecosystem for both buyers and innovators.

## 📋 Table of Contents

- [SaaS/Hosted Platforms](#saashosted-platforms)
- [Open-Source GitHub Projects](#open-source-github-projects)
- [How to Contribute](#how-to-contribute)
- [Support](#support)
- [Disclaimer](#disclaimer)

---

## SaaS/Hosted Platforms

| Platform | Description | Pricing (Starting Tier) | Free Tier / Trial Limits | Company Size (Revenue/Valuation) |
|----------|-------------|-------------------------|---------------------------|----------------------------------|
| **Oracle Retail (Xstore POS & Merchandising)** | Enterprise retail operations platform uniting Xstore POS, omnichannel order brokering, merchandising, inventory planning, and customer engagement for global retailers. | Custom enterprise pricing (typically $500K–$5M+ annually for full suite) | No free tier; 30–90 day paid pilot/proof-of-concept available for qualified enterprises | **~$50B+ revenue** (Oracle FY2024: $53B; Retail vertical is multi-billion) |
| **NCR Voyix** | Global retail and hospitality commerce platform powering enterprise POS lanes, self-checkout systems, fuel/convenience retail, and cloud store operations. | Custom enterprise pricing ($200K–$3M+ annually) | No free tier; 30–60 day pilot programs for enterprise prospects | **~$7.4B revenue** (NCR Voyix FY2023: $7.4B) |
| **Manhattan Associates (Manhattan Active Omni)** | Enterprise cloud-native omnichannel retail suite uniting POS, Distributed Order Management (DOM), store fulfillment (BOPIS), and warehouse management. | Custom SaaS pricing ($300K–$2M+ annually) | No free tier; 30–90 day sandbox/trial for qualified buyers | **~$900M revenue** (FY2023: $893M; Market cap ~$11B) |
| **Aptos** | Enterprise unified commerce solution delivering mobile-first POS, clienteling, CRM, order management, and merchandise lifecycle planning for specialty retailers. | Custom enterprise pricing ($200K–$1.5M+ annually) | No free tier; 30–60 day trial/sandbox for qualified retailers | **~$300–500M revenue** (Private; backed by Goldman Sachs, valuation ~$1B+) |
| **Shopify POS** | Unified omnichannel Point-of-Sale system synchronizing in-store registers, mobile tap-to-pay hardware, inventory, customer profiles, and online Shopify storefronts. | **$89/mo** (Shopify POS Pro per location) + Shopify plan ($29–$299/mo) | **14-day free trial** (full features); POS Lite free with any Shopify plan (basic register only) | **~$7.1B revenue** (FY2024: $7.06B; Market cap ~$120B) |
| **Square Point of Sale** | All-in-one POS hardware and software ecosystem tailored for retail, restaurants, and service businesses with integrated payments, inventory, loyalty, and team payroll. | **Free** (Standard POS); **$60/mo/location** (Square for Retail Plus); **$29/mo/location** (Square for Restaurants Plus) | **Forever Free tier**: Unlimited transactions, basic inventory, 1 register, online store; No trial needed | **~$6.5B revenue** (Block FY2024: $22.5B total; Square seller ecosystem ~$6.5B; Market cap ~$45B) |
| **Toast POS** | Restaurant-focused cloud POS and management suite uniting tableside ordering, Kitchen Display Systems (KDS), online ordering, gift cards, and labor management. | **$69/mo/terminal** (Starter); **$165/mo/terminal** (Growth); Custom for Enterprise | **No forever free tier**; **30-day free trial** (full features, hardware not included) | **~$4.1B revenue** (FY2024: $4.1B; Market cap ~$22B) |
| **Lightspeed Retail (inc. Vend)** | Cloud POS and retail management platform featuring multi-store inventory matrices, vendor purchase orders, serial number tracking, and integrated e-commerce. | **$89/mo** (Lean - 1 register); **$149/mo** (Standard - 2 registers); **$269/mo** (Advanced - 5 registers) | **14-day free trial** (full features); No forever free tier | **~$900M revenue** (FY2024: $909M; Market cap ~$5.5B) |
| **Clover (by Fiserv)** | Smart POS terminal and cloud business management platform offering customizable retail/dining workflows, contactless payments, inventory, and an app marketplace. | **$14.95/mo** (Register Lite); **$49.95/mo** (Register); **$69.95/mo** (Counter Service); + hardware costs | **30-day free trial** (software only); Hardware purchase required ($499–$1,649) | **~$18B revenue** (Fiserv FY2023: $18.3B total; Clover segment ~$1–2B; Market cap ~$110B) |
| **ERPLY** | Cloud-based retail POS and inventory ERP platform offering offline-capable registers, loyalty programs, warehouse management, and open REST APIs. | **$200/mo** (Standard - 3 registers); **$400/mo** (Professional - 10 registers); Custom for Enterprise | **30-day free trial** (full features); No forever free tier | **~$20–50M revenue** (Private; ~10,000+ customers globally) |

> **Note**: Pricing reflects 2024/2025 published rates for US markets. Enterprise tiers are typically custom-quoted. Always verify current pricing on vendor websites.

---

## Open-Source GitHub Projects

| Project | GitHub_Stars | Description |
|---------|-------|-------------|
| **[odoo/odoo](https://github.com/odoo/odoo)** | [![Stars](https://img.shields.io/github/stars/odoo/odoo?style=social&color=white)](https://github.com/odoo/odoo/stargazers) **56,451** | Flagship open-source web-based POS working offline/online on any tablet or terminal, seamlessly integrated with Odoo Inventory, Accounting, Loyalty, E-Commerce, and Restaurant floor/KDS views. |
| **[juspay/hyperswitch](https://github.com/juspay/hyperswitch)** | [![Stars](https://img.shields.io/github/stars/juspay/hyperswitch?style=social&color=white)](https://github.com/juspay/hyperswitch/stargazers) **46,601** | Open-source payment switch written in Rust enabling retail platforms to route card, UPI, and digital wallet transactions across multiple payment gateways with failover. |
| **[frappe/erpnext](https://github.com/frappe/erpnext)** | [![Stars](https://img.shields.io/github/stars/frappe/erpnext?style=social&color=white)](https://github.com/frappe/erpnext/stargazers) **42,101** | Full-featured open-source retail ERP and offline-capable POS interface supporting barcode scanning, multi-warehouse stock updates, customer loyalty points, and GST/VAT invoicing. |
| **[appsmithorg/appsmith](https://github.com/appsmithorg/appsmith)** | [![Stars](https://img.shields.io/github/stars/appsmithorg/appsmith?style=social&color=white)](https://github.com/appsmithorg/appsmith/stargazers) **41,367** | Low-code framework for building custom store-associate inventory lookup tablets, price-checker kiosks, and RMA return portals. |
| **[medusajs/medusa](https://github.com/medusajs/medusa)** | [![Stars](https://img.shields.io/github/stars/medusajs/medusa?style=social&color=white)](https://github.com/medusajs/medusa/stargazers) **37,690** | Modern, modular open-source commerce engine providing unified product catalogs, multi-warehouse stock, and APIs to power custom headless web/mobile POS registers. |
| **[bagisto/bagisto](https://github.com/bagisto/bagisto)** | [![Stars](https://img.shields.io/github/stars/bagisto/bagisto?style=social&color=white)](https://github.com/bagisto/bagisto/stargazers) **28,530** | Open-source Laravel e-commerce and retail platform extensible with offline-capable POS outlets, barcode printing, and centralized multi-store inventory management. |
| **[Budibase/budibase](https://github.com/Budibase/budibase)** | [![Stars](https://img.shields.io/github/stars/Budibase/budibase?style=social&color=white)](https://github.com/Budibase/budibase/stargazers) **28,469** | Low-code platform for building custom store-associate inventory lookup tablets, price-checker kiosks, and RMA return portals. |
| **[saleor/saleor](https://github.com/saleor/saleor)** | [![Stars](https://img.shields.io/github/stars/saleor/saleor?style=social&color=white)](https://github.com/saleor/saleor/stargazers) **23,657** | High-performance open-source GraphQL commerce backend ideal for building unified omnichannel retail apps sharing real-time inventory between online stores and physical POS. |
| **[inventree/InvenTree](https://github.com/inventree/InvenTree)** | [![Stars](https://img.shields.io/github/stars/inventree/InvenTree?style=social&color=white)](https://github.com/inventree/InvenTree/stargazers) **8,167** | Modern open-source inventory management system featuring mobile barcode scanning, bin/aisle location tracking, supplier purchase orders, and low-stock alerts. |
| **[btcpayserver/btcpayserver](https://github.com/btcpayserver/btcpayserver)** | [![Stars](https://img.shields.io/github/stars/btcpayserver/btcpayserver?style=social&color=white)](https://github.com/btcpayserver/btcpayserver/stargazers) **7,965** | Self-hosted, zero-fee open-source payment processor featuring a built-in web Point-of-Sale keypad and QR checkout app for physical retail stores and cafes. |
| **[dolibarr/dolibarr](https://github.com/dolibarr/dolibarr)** | [![Stars](https://img.shields.io/github/stars/dolibarr/dolibarr?style=social&color=white)](https://github.com/dolibarr/dolibarr/stargazers) **7,960** | All-in-one open-source SMB ERP including TakePOS—a responsive touchscreen POS supporting retail stores, bars/restaurants, split payments, and automated accounting journals. |
| **[opensourcepos/opensourcepos](https://github.com/opensourcepos/opensourcepos)** | [![Stars](https://img.shields.io/github/stars/opensourcepos/opensourcepos?style=social&color=white)](https://github.com/opensourcepos/opensourcepos/stargazers) **4,551** | Lightweight, web-based open-source POS system built on PHP/CodeIgniter featuring barcode generation, item kits, supplier tracking, multi-register support, and tax reporting. |
| **[tastyigniter/TastyIgniter](https://github.com/tastyigniter/TastyIgniter)** | [![Stars](https://img.shields.io/github/stars/tastyigniter/TastyIgniter?style=social&color=white)](https://github.com/tastyigniter/TastyIgniter/stargazers) **3,905** | Modern open-source restaurant online ordering, table reservation, and POS management platform built with Laravel for cafes, takeaways, and multi-location restaurants. |
| **[kimai/kimai](https://github.com/kimai/kimai)** | [![Stars](https://img.shields.io/github/stars/kimai/kimai?style=social&color=white)](https://github.com/kimai/kimai/stargazers) **5,212** | Open-source web time-tracking and shift clock-in tool useful for retail store managers tracking hourly associate shifts and labor hours. |
| **[juspay/hyperswitch](https://github.com/juspay/hyperswitch)** | [![Stars](https://img.shields.io/github/stars/juspay/hyperswitch?style=social&color=white)](https://github.com/juspay/hyperswitch/stargazers) **4,660** | Open-source payment switch written in Rust enabling retail platforms to route card, UPI, and digital wallet transactions across multiple payment gateways with failover. |
| **[python-escpos/python-escpos](https://github.com/python-escpos/python-escpos)** | [![Stars](https://img.shields.io/github/stars/python-escpos/python-escpos?style=social&color=white)](https://github.com/python-escpos/python-escpos/stargazers) **1,330** | Essential open-source hardware driver library for controlling ESC/POS thermal receipt printers, barcode generators, and RJ11 cash drawers over USB, Serial, and Network. |
| **[qzind/tray](https://github.com/qzind/tray)** | [![Stars](https://img.shields.io/github/stars/qzind/tray?style=social&color=white)](https://github.com/qzind/tray/stargazers) **1,087** | Open-source cross-platform browser plugin enabling web-based POS applications to send raw ESC/POS, ZPL, and EPL commands directly to local receipt and barcode label printers. |
| **[apache/ofbiz](https://github.com/apache/ofbiz)** | [![Stars](https://img.shields.io/github/stars/apache/ofbiz?style=social&color=white)](https://github.com/apache/ofbiz/stargazers) **804** | Enterprise-grade Apache open-source automation suite offering terminal POS capabilities, omnichannel catalog management, warehouse fulfillment, and general ledger accounting. |
| **[idempiere/idempiere](https://github.com/idempiere/idempiere)** | [![Stars](https://img.shields.io/github/stars/idempiere/idempiere?style=social&color=white)](https://github.com/idempiere/idempiere/stargazers) **683** | Enterprise open-source ERP/SCM platform with multi-organization retail POS extensions, automated replenishment, and distribution center workflows. |
| **[NeoRazorX/facturascripts](https://github.com/NeoRazorX/facturascripts)** | [![Stars](https://img.shields.io/github/stars/NeoRazorX/facturascripts?style=social&color=white)](https://github.com/NeoRazorX/facturascripts/stargazers) **511** | Fast PHP open-source ERP with a touchscreen TPV/POS plugin supporting barcode readers and thermal tickets. |
| **[resilient-tech/india-compliance](https://github.com/resilient-tech/india-compliance)** | [![Stars](https://img.shields.io/github/stars/resilient-tech/india-compliance?style=social&color=white)](https://github.com/resilient-tech/india-compliance/stargazers) **294** | Open-source Indian GST e-Invoicing and B2C/B2B tax compliance integrated with ERPNext retail POS. |
| **[floreantpos/floreantpos](https://github.com/floreantpos/floreantpos)** | [![Stars](https://img.shields.io/github/stars/floreantpos/floreantpos?style=social&color=white)](https://github.com/floreantpos/floreantpos/stargazers) **20** | Mature open-source restaurant and bar Point-of-Sale system built in Java featuring kitchen ticket printing, split checks, table management, and tip tracking. |
| **[chromispos/ChromisPOS](https://github.com/chromispos/ChromisPOS)** | [![Stars](https://img.shields.io/github/stars/chromispos/ChromisPOS?style=social&color=white)](https://github.com/chromispos/ChromisPOS/stargazers) **23** | Popular open-source retail and hospitality Point-of-Sale system offering multi-terminal sync, stock control, promotions, customer accounts, and thermal printer support. |

> **Note**: Stars_Counts fetched December 2024. Some repos listed in original README returned 404 (unicenta/unicentaopos, micwallace/wallacepos, sambaPOS/SambaPOS) and are omitted.

---

## How to Contribute

Contributions welcome! Open a PR to add/update entries. Keep descriptions factual and link to official sites.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-entry`)
3. Add your entry to the appropriate table (SaaS or Open-Source)
4. Ensure alphabetical or logical ordering
5. Submit a Pull Request

---

## ⭐ Star History

[![Star History Chart](https://star-history.dera.page/svg?repos=ishandutta2007/Awesome-Retail-Management-POS&type=date&legend=top-left)](https://star-history.dera.page/#ishandutta2007/Awesome-Retail-Management-POS&type=date&legend=top-left)

[![Star History Chart](https://www.star-history.com/svg?repos=ishandutta2007/Awesome-Retail-Management-POS&type=date&legend=top-left)](https://www.star-history.com/#ishandutta2007/Awesome-Retail-Management-POS&type=date&legend=top-left)

---

## Support

If you find this curated list helpful, please consider:

- ⭐ **Starring** this repository
- 🍴 **Forking** and sharing with your network
- 📢 **Sharing** on social media
- ☕ **Buying a coffee** via [GitHub Sponsors](https://github.com/sponsors/ishandutta2007)

Your support helps maintain and expand this resource for the retail tech community. Thank you! 🙏

---

## Disclaimer

This repository is a curated list for informational purposes only. It is not affiliated with, endorsed by, or sponsored by any of the companies or projects listed. Pricing, features, and company metrics are based on publicly available information as of December 2024 and may have changed. Always verify details on official websites before making business decisions.

---

<a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-%E2%9C%94-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a>
<a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a>
<a href="https://github.com/ishandutta2007"><img alt="GitHub followers" src="https://img.shields.io/github/followers/ishandutta2007?label=Follow" /></a>
