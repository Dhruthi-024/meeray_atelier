import urllib.request
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

ids = [
    '1515347619362-e6fdfc62d4ce', '1496747611176-843222e1e57c', '1539008835657-9e8e9680c956', 
    '1572804013309-59a88b7e92f1', '1591369822095-e87a5814e4b4', '1581044734584-eb8b408dc33f', 
    '1603344797033-f0f4f587d1df', '1623609164059-71286b1c0ea6', '1503341455253-b2e723bb3dbb', 
    '1485231183945-fe8db1420d43', '1520038419688-69cb9f3f4e24', '1512436991641-f62846465494', 
    '1583391733958-d19f07c80525', '1509939223126-5a3d42bcda02', '1610034680879-1bf4529f52f3', 
    '1604908176997-125f25cc6f3d', '1522438823541-d077e0a978e1', '1501196354995-c951910bc064', 
    '1516483638261-f4085b46e300', '1495385794353-83cbde3d53fb'
]
bad_ones = []
for i in ids:
    try:
        url = f'https://images.unsplash.com/photo-{i}?w=400&h=550&fit=crop&q=80'
        req = urllib.request.Request(url, method='HEAD')
        req.add_header('User-Agent', 'Mozilla/5.0')
        res = urllib.request.urlopen(req, context=ctx)
        if res.status >= 400:
            bad_ones.append(i)
    except Exception as e:
        bad_ones.append(i)

print('BAD IDS:')
for b in bad_ones:
    print(b)
