# from odoo import http


# class Matenimiento(http.Controller):
#     @http.route('/matenimiento/matenimiento', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/matenimiento/matenimiento/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('matenimiento.listing', {
#             'root': '/matenimiento/matenimiento',
#             'objects': http.request.env['matenimiento.matenimiento'].search([]),
#         })

#     @http.route('/matenimiento/matenimiento/objects/<model("matenimiento.matenimiento"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('matenimiento.object', {
#             'object': obj
#         })


