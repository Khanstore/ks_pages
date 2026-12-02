# -*- coding: utf-8 -*-
from urllib.parse import quote
from odoo import http
from odoo.http import request


class VictoryDayLandingController(http.Controller):

    @http.route(['/v', '/victory-day'], type='http', auth='public', website=True, sitemap=True)
    def victory_day_landing(self, name=None, rank=None, **kwargs):
        whatsapp_number = "8801720569256"

        default_items = [
            {
                'code': 'RIBBON-SET',
                'title': 'সার্ভিস রিবন',
                'subtitle': 'চাকুরির বয়স/ পোস্টিং /পদক প্রাপ্তির কারনে পরিবর্তিত হয়',
                'image_url': '/ks_pages/static/src/img/ribbons_showcase.jpg',
                'badge': 'Most Requested',
                'whatsapp_url': f"https://wa.me/{whatsapp_number}?text={quote('Assalamu Alaikum Khan Store, I need to order/update my Police Service Ribbons for Victory Day.')}",
            },
            {
                'code': 'MEDAL-FULL',
                'title': 'টিউনিক ও মেসকিট এর মেডেল',
                'subtitle': 'টিউনিক এর জন্য মেডেল এবং মেসকিট এর জন্য মিনিয়েচার মেডেল',
                'image_url': '/ks_pages/static/src/img/medals_showcase.jpg',
                'badge': 'Regulation Standard',
                'whatsapp_url': f"https://wa.me/{whatsapp_number}?text={quote('Assalamu Alaikum Khan Store, I need details and pricing for Ceremonial Medals for Victory Day.')}",
            },
            {
                'code': 'AIGUILLETTE',
                'title': 'সেরেমনিয়াল ঈগুলেট',
                'subtitle': 'ধাতব সলাকা যুক্ত সোনালি/রুপালি/নেভী ব্লু রং এর এগুইলেট ',
                'image_url': '/ks_pages/static/src/img/aiguillette_showcase.jpg',
                'badge': 'Parade Ready',
                'whatsapp_url': f"https://wa.me/{whatsapp_number}?text={quote('Assalamu Alaikum Khan Store, I would like to order a Ceremonial Aiguillette for Victory Day.')}",
            },
            {
                'code': 'PEAKED-CAP',
                'title': 'পীকড ক্যাপ ',
                'subtitle': 'টিউনিকের সাথের সেরেমনিয়াল ক্যাপ ',
                'image_url': '/ks_pages/static/src/img/peaked_cap.jpg',
                'badge': 'Tunic Cap',
                'whatsapp_url': f"https://wa.me/{whatsapp_number}?text={quote('Assalamu Alaikum Khan Store, I need an Official Ceremonial peaked cap for Victory Day.')}",
            },
            {
                'code': 'UNIFORM-TIE',
                'title': 'অফিসিয়াল সিরিমনিয়াল টাই ',
                'subtitle': 'নেভী ব্লু টাই',
                'image_url': '/ks_pages/static/src/img/ties_showcase.jpg',
                'badge': 'সার্ভিস টাই',
                'whatsapp_url': f"https://wa.me/{whatsapp_number}?text={quote('Assalamu Alaikum Khan Store, I need an Official Ceremonial Tie & uniform accessories for Victory Day.')}",
            },
            {
                'code': 'METALLIC-NAME',
                'title': 'পিতলের তৈরী নাম ফলক ',
                'subtitle': 'টিউনিক ও মেসকিট এর জন্য',
                'image_url': '/ks_pages/static/src/img/name_plate.jpg',
                'badge': 'মেটালিক নাম ফলক',
                'whatsapp_url': f"https://wa.me/{whatsapp_number}?text={quote('Assalamu Alaikum Khan Store, I need a metallic Name tag for Victory Day.')}",
            },
            {
                'code': 'METALLIC-BUTTON',
                'title': 'নতুন লোগো সহ ধাতব বুতাম  ',
                'subtitle': 'টিউনিক ও মেসকিট এর জন্য পিতল/ লোহার তৈরি বুতাম',
                'image_url': '/ks_pages/static/src/img/button.jpg',
                'badge': 'মেটালিক বুতাম',
                'whatsapp_url': f"https://wa.me/{whatsapp_number}?text={quote('Assalamu Alaikum Khan Store, I need a metallic buttons for Victory Day.')}",
            },
            {
                'code': 'OFFICER-STICK',
                'title': 'Command stick  ',
                'subtitle': 'অফিসারদের জন্য Command Stick',
                'image_url': '/ks_pages/static/src/img/stick.jpg',
                'badge': 'Officers Stick',
                'whatsapp_url': f"https://wa.me/{whatsapp_number}?text={quote('Assalamu Alaikum Khan Store, I need a Swagar Stick for Victory Day.')}",
            },
        ]

        officer_greeting = "Honourable Police Officer"
        if rank and name:
            officer_greeting = f"Dear {rank} {name}"
        elif name:
            officer_greeting = f"Dear Sir {name}"

        general_wa_msg = quote(
            "Assalamu Alaikum Khan Store, I received the Victory Day ceremonial uniform alert and would like to update my ribbons, medals, tie, and aiguillette."
        )

        values = {
            'officer_greeting': officer_greeting,
            'whatsapp_number': whatsapp_number,
            'general_whatsapp_url': f"https://wa.me/{whatsapp_number}?text={general_wa_msg}",
            'default_items': default_items,
        }
        return request.render('ks_pages.victory_day_page', values)
