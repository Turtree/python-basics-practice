domain = input('address: ')

FQDN = domain.split('/')[2]
FQDN_LAST = FQDN.split('.')[-1]
print(f"domain = {FQDN_LAST}")