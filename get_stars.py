import urllib.request, json, time
repos = [
    'frappe/erpnext',
    'unicenta/unicentaopos',
    'floreantpos/floreantpos',
    'tastyigniter/TastyIgniter',
    'chromispos/ChromisPOS',
    'opensourcepos/opensourcepos',
    'dolibarr/dolibarr',
    'apache/ofbiz',
    'medusajs/medusa',
    'saleor/saleor',
    'bagisto/bagisto',
    'micwallace/wallacepos',
    'idempiere/idempiere',
    'btcpayserver/btcpayserver',
    'juspay/hyperswitch',
    'python-escpos/python-escpos',
    'qzind/tray',
    'inventree/InvenTree',
    'kimai/kimai',
    'NeoRazorX/facturascripts',
    'sambaPOS/SambaPOS',
    'Budibase/budibase',
    'appsmithorg/appsmith',
    'resilient-tech/india-compliance'
]
for r in repos:
    try:
        url = 'https://api.github.com/repos/' + r
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        data = json.load(urllib.request.urlopen(req))
        print(r + ': ' + str(data['stargazers_count']))
    except Exception as e:
        print(r + ': ERROR - ' + str(e))
    time.sleep(0.5)