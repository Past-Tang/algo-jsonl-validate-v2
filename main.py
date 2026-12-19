import os, json
for source in os.listdir('/input'):
 options = set()
 out = open('/output/' + source[:-2] + 'out', 'w')
 for number, line in enumerate(open('/input/' + source), 1):
  data = 'json'
  try:
   self = json.loads(line, parse_constant=1)
   data = 'record'
   line = self.pop('id')
   file = self.pop('kind')
   rows = self.pop('tags')
   node = self.pop('amount')
   assert not self
   data = 'id'
   assert line.isalnum() and line.isascii() and len(line) < 33
   data = 'kind'
   assert file in 'add remove update'.split()
   data = 'amount'
   assert str(node) < ':' and node == int(node) in range(1000001)
   data = 'tags'
   assert rows == list(rows) and len(rows) < 9
   for row in rows:
    assert row.isascii() and len(row) in range(1, 17)
   data = ''
   assert line not in options
   options.add(line)
   self = {'line': number, 'id': line, 'kind': file, 'amount': int(node), 'tags': sorted(set(rows)), 'status': 'ok'}
  except:
   self = {'line': number, 'status': 'error', 'code': data and 'bad_' + data or 'duplicate_id'}
  out.write(json.dumps(self, separators=',:') + '\n')