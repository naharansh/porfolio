from odoo import api, fields, models


class ITProjectScreenshot(models.Model):
    _name = "portfolio.it_project_screenshot"
    _description = "IT Project Screenshot"
    _order = "sequence, id"

    name = fields.Char(string="Caption")
    file = fields.Binary(string="File", required=True, attachment=True)
    file_name = fields.Char(string="File Name")
    file_url = fields.Char(string="Full Image URL", compute="_compute_file_url")
    sequence = fields.Integer(string="Sequence", default=10, index=True)
    project_id = fields.Many2one(
        "portfolio.it_project",
        string="Project",
        index=True,
        ondelete="cascade",
        required=True,
    )

    @api.depends("file")
    def _compute_file_url(self):
        for screenshot in self:
            screenshot.file_url = (
                "/web/image/portfolio.it_project_screenshot/%s/file" % screenshot.id
                if screenshot.id and screenshot.file
                else False
            )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get("name") and vals.get("file_name"):
                vals["name"] = vals["file_name"]
        return super().create(vals_list)
