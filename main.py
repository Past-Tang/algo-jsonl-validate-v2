import os, json
size, = os.listdir('/input')
options = set()
out = open('/output/' + size[:-2] + 'out', 'x')
for number, line in enumerate(open('/input/' + size), 1):
    code = 'json'
    try:
        dist = json.loads(line, parse_constant = 1)
        code = 'record'
        nd = dist.pop('kind')
        line = dist.pop('id')
        rows = dist.pop('tags')
        node = dist.pop('amount')
        assert not dist
        code = 'id'
        assert line.isalnum() and line.isascii() and len(line) < 33
        code = 'kind'
        assert nd in 'add remove update'.split()
        code = 'amount'
        assert node == int(node) in range(1000001) and str(node) < '='
        code = 'tags'
        assert rows.sort and len(rows) < 9 and all(row.isascii() and len(row) in range(1, 17) for row in rows)
        code = 0
        assert line not in options
        options.add(line)
        dist = dict(line = number, id = line, kind = nd, amount = int(node), tags = sorted(set(rows)), status = 'ok')
    except:
        dist = dict(line = number, status = 'error', code = code and 'bad_' + code or 'duplicate_id')
    out.write(json.dumps(dist, separators = ',:') + '\n')