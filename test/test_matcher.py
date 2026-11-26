# Copyright (C) 2021- Swedish Meteorological and Hydrological Institute (SMHI)
#
# This file is part of baltrad-exchange.
#
# baltrad-exchange is free software: you can redistribute it and/or modify
# it under the terms of the GNU Lesser General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# baltrad-exchange is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
# See the GNU Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public License
# along with baltrad-exchange.  If not, see <http://www.gnu.org/licenses/>.
###############################################################################

## Tests baltrad.exchange.matching.filters

## @file
## @author Anders Henja, SMHI
## @date 2021-08-18
from __future__ import absolute_import

import unittest
import datetime

from bexchange.matching import metadata_matcher, filters

from baltrad.bdbcommon import oh5, expr
from baltrad.bdbcommon.oh5.meta import Metadata
from baltrad.bdbcommon.oh5.node import Attribute, Group

class test_matcher(unittest.TestCase):
    def setUp(self):
        self._matcher = metadata_matcher.metadata_matcher()
        self._manager = filters.filter_manager()
    
    def tearDown(self):
        self._matcher = None

    def test_always(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))

        v = {"filter_type":"always_filter", "value":""}

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def test_and_always(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))

        v = {"filter_type": "and_filter", "value": [{"filter_type":"always_filter", "value":""}, {"filter_type":"always_filter", "value":""}]}

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def test_and_2_values(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))

        v = {"filter_type": "and_filter", 
             "value": [
              {"filter_type": "attribute_filter",  "name": "/what/source", "operation": "=", "value_type": "string", "value": ["WMO:02606"]},
              {"filter_type": "attribute_filter",  "name": "/what/date", "operation": "=", "value_type": "string", "value": ["20000102"]}
             ]
            }

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def test_and_3_values(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))

        v = {"filter_type": "and_filter", 
             "value": [
              {"filter_type": "attribute_filter",  "name": "/what/source", "operation": "=", "value_type": "string", "value": ["WMO:02606"]},
              {"filter_type": "attribute_filter",  "name": "/what/date", "operation": "=", "value_type": "string", "value": ["20000102"]},
              {"filter_type": "attribute_filter",  "name": "/what/time", "operation": "=", "value_type": "string", "value": ["120500"]}
             ]
            }

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def test_and_4_values(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))

        v = {"filter_type": "and_filter", 
             "value": [
              {"filter_type": "attribute_filter",  "name": "/what/source", "operation": "=", "value_type": "string", "value": ["WMO:02606"]},
              {"filter_type": "attribute_filter",  "name": "/what/date", "operation": "=", "value_type": "string", "value": ["20000102"]},
              {"filter_type": "attribute_filter",  "name": "/what/time", "operation": "=", "value_type": "string", "value": ["120500"]},
              {"filter_type": "attribute_filter",  "name": "/what/object", "operation": "=", "value_type": "string", "value": ["pvol"]}
             ]
            }

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def test_and_4_values_False(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))

        v = {"filter_type": "and_filter", 
             "value": [
              {"filter_type": "attribute_filter",  "name": "/what/source", "operation": "=", "value_type": "string", "value": ["WMO:02606"]},
              {"filter_type": "attribute_filter",  "name": "/what/date", "operation": "=", "value_type": "string", "value": ["20000102"]},
              {"filter_type": "attribute_filter",  "name": "/what/time", "operation": "=", "value_type": "string", "value": ["120500"]},
              {"filter_type": "attribute_filter",  "name": "/what/object", "operation": "=", "value_type": "string", "value": ["scan"]}
             ]
            }

        ifilter = self._manager.from_value(v)

        self.assertEqual(False, self._matcher.match(meta, ifilter.to_xpr()))

    def test_or_2_values(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))

        v = {"filter_type": "or_filter", 
             "value": [
              {"filter_type": "attribute_filter",  "name": "/what/source", "operation": "=", "value_type": "string", "value": ["WMO:02606"]},
              {"filter_type": "attribute_filter",  "name": "/what/date", "operation": "=", "value_type": "string", "value": ["20000102"]}
             ]
            }

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def test_or_2_values_oneTrue(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))

        v = {"filter_type": "or_filter", 
             "value": [
              {"filter_type": "attribute_filter",  "name": "/what/source", "operation": "=", "value_type": "string", "value": ["WMO:02606"]},
              {"filter_type": "attribute_filter",  "name": "/what/date", "operation": "=", "value_type": "string", "value": ["20260102"]}
             ]
            }

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def test_or_3_values(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))

        v = {"filter_type": "or_filter", 
             "value": [
              {"filter_type": "attribute_filter",  "name": "/what/source", "operation": "=", "value_type": "string", "value": ["WMO:02606"]},
              {"filter_type": "attribute_filter",  "name": "/what/date", "operation": "=", "value_type": "string", "value": ["20000102"]},
              {"filter_type": "attribute_filter",  "name": "/what/time", "operation": "=", "value_type": "string", "value": ["120500"]}
             ]
            }

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def test_or_3_values_twoFalse(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))

        v = {"filter_type": "or_filter", 
             "value": [
              {"filter_type": "attribute_filter",  "name": "/what/source", "operation": "=", "value_type": "string", "value": ["WMO:02606"]},
              {"filter_type": "attribute_filter",  "name": "/what/date", "operation": "=", "value_type": "string", "value": ["20260102"]},
              {"filter_type": "attribute_filter",  "name": "/what/time", "operation": "=", "value_type": "string", "value": ["130500"]}
             ]
            }

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def test_or_4_values(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))

        v = {"filter_type": "or_filter", 
             "value": [
              {"filter_type": "attribute_filter",  "name": "/what/source", "operation": "=", "value_type": "string", "value": ["WMO:02606"]},
              {"filter_type": "attribute_filter",  "name": "/what/date", "operation": "=", "value_type": "string", "value": ["20000102"]},
              {"filter_type": "attribute_filter",  "name": "/what/time", "operation": "=", "value_type": "string", "value": ["120500"]},
              {"filter_type": "attribute_filter",  "name": "/what/object", "operation": "=", "value_type": "string", "value": ["pvol"]}
             ]
            }

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def test_or_4_values_threeFalse(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))

        v = {"filter_type": "or_filter", 
             "value": [
              {"filter_type": "attribute_filter",  "name": "/what/source", "operation": "=", "value_type": "string", "value": ["WMO:02606"]},
              {"filter_type": "attribute_filter",  "name": "/what/date", "operation": "=", "value_type": "string", "value": ["20260102"]},
              {"filter_type": "attribute_filter",  "name": "/what/time", "operation": "=", "value_type": "string", "value": ["130500"]},
              {"filter_type": "attribute_filter",  "name": "/what/object", "operation": "=", "value_type": "string", "value": ["scan"]}
             ]
            }

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def test_or_4_values_allFalse(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))

        v = {"filter_type": "and_filter", 
             "value": [
              {"filter_type": "attribute_filter",  "name": "/what/source", "operation": "=", "value_type": "string", "value": ["WMO:02607"]},
              {"filter_type": "attribute_filter",  "name": "/what/date", "operation": "=", "value_type": "string", "value": ["20260102"]},
              {"filter_type": "attribute_filter",  "name": "/what/time", "operation": "=", "value_type": "string", "value": ["130500"]},
              {"filter_type": "attribute_filter",  "name": "/what/object", "operation": "=", "value_type": "string", "value": ["scan"]}
             ]
            }

        ifilter = self._manager.from_value(v)

        self.assertEqual(False, self._matcher.match(meta, ifilter.to_xpr()))

    def test_match_partly_in_1(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))
        meta.add_node("/", Group("dataset1"))
        meta.add_node("/dataset1", Group("how"))
        meta.add_node("/dataset1/how", Attribute("malfunc", "False"))
        meta.add_node("/", Group("dataset2"))
        meta.add_node("/dataset2", Group("how"))
        meta.add_node("/dataset2/how", Attribute("malfunc", "True"))

        v = {"filter_type": "attribute_filter",  "name": "how/malfunc", "operation": "in", "value_type": "string", "value": ["False"]}

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def test_match_partly_in_2(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))
        meta.add_node("/", Group("dataset1"))
        meta.add_node("/dataset1", Group("how"))
        meta.add_node("/dataset1/how", Attribute("malfunc", "True"))
        meta.add_node("/", Group("dataset2"))
        meta.add_node("/dataset2", Group("how"))
        meta.add_node("/dataset2/how", Attribute("malfunc", "True"))

        v = {"filter_type": "attribute_filter",  "name": "how/malfunc", "operation": "in", "value_type": "string", "value": ["False"]}

        ifilter = self._manager.from_value(v)

        self.assertEqual(False, self._matcher.match(meta, ifilter.to_xpr()))

    def test_match_partly_not_in_1(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))
        meta.add_node("/", Group("dataset1"))
        meta.add_node("/dataset1", Group("how"))
        meta.add_node("/dataset1/how", Attribute("malfunc", "False"))
        meta.add_node("/", Group("dataset2"))
        meta.add_node("/dataset2", Group("how"))
        meta.add_node("/dataset2/how", Attribute("malfunc", "True"))

        v = {"filter_type": "attribute_filter",  "name": "how/malfunc", "operation": "not_in", "value_type": "string", "value": ["True"]}

        ifilter = self._manager.from_value(v)

        self.assertEqual(False, self._matcher.match(meta, ifilter.to_xpr()))

    def test_match_partly_not_in_2(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))
        meta.add_node("/", Group("dataset1"))
        meta.add_node("/dataset1", Group("how"))
        meta.add_node("/dataset1/how", Attribute("malfunc", "False"))
        meta.add_node("/", Group("dataset2"))
        meta.add_node("/dataset2", Group("how"))
        meta.add_node("/dataset2/how", Attribute("malfunc", "False"))

        v = {"filter_type": "attribute_filter",  "name": "how/malfunc", "operation": "not_in", "value_type": "string", "value": ["True"]}

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def test_match_eq(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(2000, 1, 2)))
        meta.add_node("/what", Attribute("time", datetime.time(12, 5)))
        meta.add_node("/what", Attribute("object", "pvol"))
        meta.add_node("/", Group("dataset1"))
        meta.add_node("/dataset1", Group("how"))
        meta.add_node("/dataset1/how", Attribute("malfunc", "False"))
        meta.add_node("/", Group("dataset2"))
        meta.add_node("/dataset2", Group("how"))
        meta.add_node("/dataset2/how", Attribute("malfunc", "True"))

        v = {"filter_type": "attribute_filter",  "name": "/dataset1/how/malfunc", "operation": "=", "value_type": "string", "value": ["False"]}
        ifilter = self._manager.from_value(v)
        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

        v = {"filter_type": "attribute_filter",  "name": "/dataset2/how/malfunc", "operation": "=", "value_type": "string", "value": ["True"]}
        ifilter = self._manager.from_value(v)
        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))


    def test_notfilter(self):
        meta = Metadata();
        meta.add_node("/", Group("what"))

        v = {"filter_type": "not_filter",
             "value": {
               "filter_type": "attribute_filter", 
               "name": "_bdb/source_name", 
               "operation": "like", 
               "value_type": "string", 
               "value": "se*"
              }
            }
        ifilter = self._manager.from_value(v)

        meta.bdb_source_name = "fipet"
        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

        meta.bdb_source_name = "skpet"
        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

        meta.bdb_source_name = "s"
        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

        meta.bdb_source_name = "sebaa"
        self.assertEqual(False, self._matcher.match(meta, ifilter.to_xpr()))

        meta.bdb_source_name = "sekaa"
        self.assertEqual(False, self._matcher.match(meta, ifilter.to_xpr()))

    def test_bdb_age(self):
        now = datetime.datetime.now(datetime.timezone.utc)
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(now.year, now.month, now.day)))
        meta.add_node("/what", Attribute("time", datetime.time(now.hour, now.minute, now.second)))
        meta.add_node("/what", Attribute("object", "pvol"))

        v = {"filter_type": "attribute_filter", "name":"_exchange/what_age", "operation":"<", "value_type":"int","value":10}

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def test_bdb_age_too_old(self):
        now = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(seconds=30)
        meta = Metadata();
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("source", "WMO:02606"))
        meta.add_node("/what", Attribute("date", datetime.date(now.year, now.month, now.day)))
        meta.add_node("/what", Attribute("time", datetime.time(now.hour, now.minute, now.second)))
        meta.add_node("/what", Attribute("object", "pvol"))

        v = {"filter_type": "attribute_filter", "name":"_exchange/what_age", "operation":"<", "value_type":"int","value":10}

        ifilter = self._manager.from_value(v)

        self.assertEqual(False, self._matcher.match(meta, ifilter.to_xpr()))
    def _create_two_scan_pvol(self):
        meta = Metadata()
        meta.add_node("/", Group("dataset1"))
        meta.add_node("/dataset1", Group("where"))
        meta.add_node("/dataset1/where", Attribute("elangle", 0.5))
        meta.add_node("/dataset1", Group("how"))
        meta.add_node("/dataset1/how", Attribute("NI", 100.0))
        meta.add_node("/", Group("dataset2"))
        meta.add_node("/dataset2", Group("where"))
        meta.add_node("/dataset2/where", Attribute("elangle", 1.0))
        meta.add_node("/dataset2", Group("how"))
        meta.add_node("/dataset2/how", Attribute("NI", 200.0))
        return meta

    def test_group_filter_same_group_matches(self):
        meta = self._create_two_scan_pvol()

        v = {"filter_type": "group_filter", "path": "dataset",
             "value": {"filter_type": "and_filter", "value": [
                 {"filter_type": "attribute_filter", "name": "where/elangle", "operation": "in", "value_type": "double", "value": [0.5]},
                 {"filter_type": "attribute_filter", "name": "how/NI", "operation": "in", "value_type": "double", "value": [100.0]}
             ]}}

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def test_group_filter_rejects_cross_group_match(self):
        meta = self._create_two_scan_pvol()

        v = {"filter_type": "group_filter", "path": "dataset",
             "value": {"filter_type": "and_filter", "value": [
                 {"filter_type": "attribute_filter", "name": "where/elangle", "operation": "in", "value_type": "double", "value": [0.5]},
                 {"filter_type": "attribute_filter", "name": "how/NI", "operation": "in", "value_type": "double", "value": [200.0]}
             ]}}

        ifilter = self._manager.from_value(v)

        self.assertEqual(False, self._matcher.match(meta, ifilter.to_xpr()))

    def test_without_group_filter_cross_group_false_positive(self):
        meta = self._create_two_scan_pvol()

        v = {"filter_type": "and_filter", "value": [
            {"filter_type": "attribute_filter", "name": "where/elangle", "operation": "in", "value_type": "double", "value": [0.5]},
            {"filter_type": "attribute_filter", "name": "how/NI", "operation": "in", "value_type": "double", "value": [200.0]}
        ]}

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def _create_pvol(self):
        meta = Metadata()
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("object", "PVOL"))
        meta.add_node("/", Group("dataset1"))
        meta.add_node("/dataset1", Group("where"))
        meta.add_node("/dataset1/where", Attribute("elangle", 0.5))
        meta.add_node("/dataset1", Group("how"))
        meta.add_node("/dataset1/how", Attribute("NI", 100.0))
        return meta

    def _create_scan(self):
        meta = Metadata()
        meta.add_node("/", Group("what"))
        meta.add_node("/what", Attribute("object", "SCAN"))
        meta.add_node("/", Group("dataset1"))
        meta.add_node("/dataset1", Group("where"))
        meta.add_node("/dataset1/where", Attribute("elangle", 0.5))
        meta.add_node("/dataset1", Group("how"))
        meta.add_node("/dataset1/how", Attribute("NI", 100.0))
        return meta

    def test_group_filter_matches_both_volume_and_scan_without_object_constraint(self):
        pvol = self._create_pvol()
        scan = self._create_scan()

        v = {"filter_type": "group_filter", "path": "dataset",
             "value": {"filter_type": "and_filter", "value": [
                 {"filter_type": "attribute_filter", "name": "where/elangle", "operation": "in", "value_type": "double", "value": [0.5]},
                 {"filter_type": "attribute_filter", "name": "how/NI", "operation": "in", "value_type": "double", "value": [100.0]}
             ]}}

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(pvol, ifilter.to_xpr()))
        self.assertEqual(True, self._matcher.match(scan, ifilter.to_xpr()))

    def test_group_filter_with_object_constraint_matches_only_scan(self):
        pvol = self._create_pvol()
        scan = self._create_scan()

        v = {"filter_type": "and_filter", "value": [
            {"filter_type": "attribute_filter", "name": "what/object", "operation": "=", "value_type": "string", "value": ["SCAN"]},
            {"filter_type": "group_filter", "path": "dataset",
             "value": {"filter_type": "and_filter", "value": [
                 {"filter_type": "attribute_filter", "name": "where/elangle", "operation": "in", "value_type": "double", "value": [0.5]},
                 {"filter_type": "attribute_filter", "name": "how/NI", "operation": "in", "value_type": "double", "value": [100.0]}
             ]}}
        ]}

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(scan, ifilter.to_xpr()))
        self.assertEqual(False, self._matcher.match(pvol, ifilter.to_xpr()))

    def _create_pvol_with_two_parameters(self):
        meta = Metadata()
        meta.add_node("/", Group("dataset1"))
        meta.add_node("/dataset1", Group("data1"))
        meta.add_node("/dataset1/data1", Group("what"))
        meta.add_node("/dataset1/data1/what", Attribute("quantity", "DBZH"))
        meta.add_node("/dataset1/data1", Group("how"))
        meta.add_node("/dataset1/data1/how", Attribute("task", "X"))
        meta.add_node("/dataset1", Group("data2"))
        meta.add_node("/dataset1/data2", Group("what"))
        meta.add_node("/dataset1/data2/what", Attribute("quantity", "TH"))
        meta.add_node("/dataset1/data2", Group("how"))
        meta.add_node("/dataset1/data2/how", Attribute("task", "Y"))
        return meta

    def test_group_filter_on_parameter_level_matches_same_parameter(self):
        meta = self._create_pvol_with_two_parameters()

        v = {"filter_type": "group_filter", "path": "dataset/data",
             "value": {"filter_type": "and_filter", "value": [
                 {"filter_type": "attribute_filter", "name": "what/quantity", "operation": "in", "value_type": "string", "value": ["DBZH"]},
                 {"filter_type": "attribute_filter", "name": "how/task", "operation": "in", "value_type": "string", "value": ["X"]}
             ]}}

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))

    def test_group_filter_on_parameter_level_rejects_cross_parameter_match(self):
        meta = self._create_pvol_with_two_parameters()

        v = {"filter_type": "group_filter", "path": "dataset/data",
             "value": {"filter_type": "and_filter", "value": [
                 {"filter_type": "attribute_filter", "name": "what/quantity", "operation": "in", "value_type": "string", "value": ["DBZH"]},
                 {"filter_type": "attribute_filter", "name": "how/task", "operation": "in", "value_type": "string", "value": ["Y"]}
             ]}}

        ifilter = self._manager.from_value(v)

        self.assertEqual(False, self._matcher.match(meta, ifilter.to_xpr()))

    def test_group_filter_on_dataset_level_is_too_coarse_for_parameter_correlation(self):
        meta = self._create_pvol_with_two_parameters()

        v = {"filter_type": "group_filter", "path": "dataset",
             "value": {"filter_type": "and_filter", "value": [
                 {"filter_type": "attribute_filter", "name": "what/quantity", "operation": "in", "value_type": "string", "value": ["DBZH"]},
                 {"filter_type": "attribute_filter", "name": "how/task", "operation": "in", "value_type": "string", "value": ["Y"]}
             ]}}

        ifilter = self._manager.from_value(v)

        self.assertEqual(True, self._matcher.match(meta, ifilter.to_xpr()))
