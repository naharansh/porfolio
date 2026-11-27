from odoo import _, api, fields, models


class CRMLead(models.Model):
    _inherit = "crm.lead"

    project_count = fields.Integer(
        string="Projects",
        compute="_compute_project_count",
        help="Number of portfolio projects sharing at least one tag with this lead/opportunity.",
    )

    @api.depends("tag_ids")
    def _compute_project_count(self):
        if not self.env.user.has_group("portfolio.group_portfolio_user"):
            self.project_count = 0
            return

        Project = self.env["portfolio.it_project"]
        for lead in self:
            lead.project_count = (
                Project.search_count([("tag_ids", "in", lead.tag_ids.ids)])
                if lead.tag_ids
                else 0
            )

    def action_view_projects(self):
        self.ensure_one()
        action = self.env.ref("portfolio.it_project_action").read()[0]
        action.update({
            "name": _("Projects"),
            "domain": (
                [("tag_ids", "in", self.tag_ids.ids)]
                if self.tag_ids
                else [("id", "in", [])]
            ),
            "context": {"create": False},
        })
        return action
