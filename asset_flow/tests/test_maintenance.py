from odoo.tests.common import TransactionCase


class TestMaintenanceAssetState(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.category = cls.env["asset.flow.asset.category"].create({"name": "Maintenance test"})
        cls.asset = cls.env["asset.flow.asset"].create({
            "name": "Maintenance test asset",
            "category_id": cls.category.id,
        })
        cls.requests = cls.env["asset.flow.maintenance"]

    def _request(self):
        return self.requests.create({"asset_id": self.asset.id})

    def test_cancel_approved_restores_available(self):
        req = self._request()
        req.action_approve()
        self.assertEqual(self.asset.state, "maintenance")
        req.action_cancel()
        self.assertEqual(req.state, "cancelled")
        self.assertEqual(self.asset.state, "available")
        self.assertFalse(self.asset.pre_maintenance_state)

    def test_multiple_requests_restore_exact_original_state(self):
        self.asset.state = "reserved"
        first = self._request()
        second = self._request()
        (first | second).action_approve()
        first.action_cancel()
        self.assertEqual(self.asset.state, "maintenance")
        second.action_resolve()
        self.assertEqual(self.asset.state, "reserved")
        self.assertFalse(self.asset.pre_maintenance_state)

    def test_cancel_pending_does_not_change_status(self):
        self.asset.state = "reserved"
        self._request().action_cancel()
        self.assertEqual(self.asset.state, "reserved")

    def test_existing_maintenance_without_snapshot_is_unchanged(self):
        self.asset.state = "maintenance"
        req = self._request()
        req.action_approve()
        req.action_cancel()
        self.assertEqual(self.asset.state, "maintenance")

    def test_external_status_change_is_not_overwritten(self):
        req = self._request()
        req.action_approve()
        self.asset.state = "retired"
        req.action_cancel()
        self.assertEqual(self.asset.state, "retired")
        self.assertFalse(self.asset.pre_maintenance_state)
