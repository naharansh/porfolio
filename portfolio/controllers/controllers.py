# from odoo import http


# class Portfolio(http.Controller):
#     @http.route('/portfolio/portfolio', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/portfolio/portfolio/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('portfolio.listing', {
#             'root': '/portfolio/portfolio',
#             'objects': http.request.env['portfolio.portfolio'].search([]),
#         })

#     @http.route('/portfolio/portfolio/objects/<model("portfolio.portfolio"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('portfolio.object', {
#             'object': obj
#         })

