import os, json
for value in os.listdir('/input'):
 counts = set()
 out = open('/output/' + value[:-2] + 'out', 'w')
 for number, line in enumerate(open('/input/' + value), 1):
  count = 'json'
  try:
   arg = json.loads(line, parse_constant=1)
   count = 'record'
   line = arg.pop('id')
   file = arg.pop('kind')
   rows = arg.pop('tags')
   node = arg.pop('amount')
   assert not arg
   count = 'id'
   assert line.isalnum() and line.isascii() and len(line) < 33
   count = 'kind'
   assert file in 'add remove update'.split()
   count = 'amount'
   assert str(node) < ':' and node == int(node) in range(1000001)
   count = 'tags'
   assert rows == list(rows) and len(rows) < 9
   for row in rows:
    assert row.isascii() and len(row) in range(1, 17)
   count = ''
   assert line not in counts
   counts.add(line)
   arg = {'line': number, 'id': line, 'kind': file, 'amount': int(node), 'tags': sorted(set(rows)), 'status': 'ok'}
  except:
   arg = {'line': number, 'status': 'error', 'code': count and 'bad_' + count or 'duplicate_id'}
  out.write(json.dumps(arg, separators=',:') + '\n')