#!/usr/bin/env python3
"""One-time migration proof against the retained v4 baseline, not a future CI gate."""
import contextlib
import hashlib
import json
import sqlite3
import unittest

# LibAtlas checks the pinned v4 input instead of the original one-time snapshot.
import rules
ROOT=rules.ROOT

class MigrationAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows,cls.common,cls.legacy,cls.digest=rules.load_source()

    def test_migration_no_loss(self):
        with contextlib.closing(sqlite3.connect(ROOT/'cloud/rules/v4/rules.db')) as db:
            original=db.execute('select * from rules_table order by _id').fetchall()
        actual=[(r['id'],r['name'],r['label'],r['type'],r['iconIndex'],int(r['isRegexRule']),r['regexName']) for r in sorted(self.rows,key=lambda r:r['id'])]
        self.assertEqual(original,actual)
        for p in ROOT.glob('*-libs/**/*.json'):
            self.assertEqual(json.loads(p.read_text()),json.loads(self.legacy[str(p.relative_to(ROOT))]))
        audit=rules.read(ROOT/'docs/migration-audit.json')
        source = ROOT / 'cloud/rules/v4/rules.db'
        self.assertEqual(audit['legacyDbSha256'], hashlib.sha256(source.read_bytes()).hexdigest())
        self.assertEqual(audit['descriptionFileCount'], len(self.legacy))
        self.assertEqual(len(audit['missingDescriptions']), sum(r['detailPath'] is None for r in self.rows))
        for row in self.rows:
            self.assertEqual(row['id'],rules.find_rule(self.rows,row['name'],row['type']))
        self.assertEqual(audit['ruleCount'], len(self.rows))

if __name__=='__main__':unittest.main()
