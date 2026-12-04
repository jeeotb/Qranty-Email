#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dựng HTML email lifecycle gói Free từ src/content.py + config.json.
Dùng: python3 build.py            -> ghi templates/free-lifecycle/*.html, subjects.json
      python3 build.py --preview  -> thêm previews/*.html (dữ liệu mẫu, có thanh tiêu đề) để chụp ảnh"""
import json, re, sys, os, html
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'src'))
from content import EMAILS
cfg = json.load(open(os.path.join(HERE, 'config.json'), encoding='utf-8'))
B = cfg['brand']
TOK = {'gia_startup': cfg['gia']['startup'], 'gia_plus': cfg['gia']['plus'], 'startup_moi_ngay': cfg['gia']['startup_moi_ngay'],
       'hau_phone': cfg['lien_he']['hau_phone'], 'email_ho_tro': cfg['lien_he']['email_ho_tro']}
TOK.update({k: v for k, v in cfg['han_muc'].items() if not k.startswith('_')})
UTM = cfg['utm']
URLS = {'LOGIN': ('{{link_dang_nhap}}', UTM['noi']['link_dang_nhap']), 'SETTINGS': ('{{link_cai_dat}}', UTM['noi']['link_cai_dat']),
        'VERIFY': ('{{link_xac_thuc}}', UTM['noi']['link_xac_thuc']),
        'ZALO': (cfg['lien_he']['zalo_oa_url'], UTM['noi']['zalo']), 'ZALO_HAU': (cfg['lien_he']['zalo_hau_url'], UTM['noi']['zalo'])}
FONT = "Arial,Helvetica,sans-serif"

def tok(s):
    return re.sub(r'\[\[(\w+)\]\]', lambda m: TOK[m.group(1)], s)
def esc(s): return html.escape(s, quote=False)
def href(code, key):
    if code.startswith('mailto:'): return code
    u, j = URLS[code]
    return f"{u}{j}{UTM['mau'].replace('{{email_key}}', key)}"
def inline(s, key):
    s = esc(tok(s))
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'\[([^\]]+)\]\((\w+)\)', lambda m: f'<a href="{href(m.group(2), key)}" style="color:{B["primary"]};text-decoration:underline;">{m.group(1)}</a>', s)
    s = s.replace(TOK['email_ho_tro'], f'<a href="mailto:{TOK["email_ho_tro"]}" style="color:{B["primary"]};text-decoration:underline;">{TOK["email_ho_tro"]}</a>')
    return s

def P(txt, key, extra=''):
    return f'<tr><td style="padding:0 0 16px 0;font-family:{FONT};font-size:16px;line-height:24px;color:#1F2937;{extra}">{inline(txt, key)}</td></tr>'

def listing(items, key, ordered):
    rows = ''
    for i, it in enumerate(items, 1):
        mark = f'{i}' if ordered else '&bull;'
        if ordered:
            m = f'<td width="28" valign="top" style="padding:0 0 10px 0;"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td width="22" height="22" align="center" bgcolor="{B["primary"]}" style="background-color:{B["primary"]};border-radius:11px;color:#FFFFFF;font-family:{FONT};font-size:13px;line-height:22px;font-weight:bold;">{mark}</td></tr></table></td>'
        else:
            m = f'<td width="28" valign="top" style="padding:0 0 10px 0;font-family:{FONT};font-size:16px;line-height:24px;color:{B["primary"]};font-weight:bold;">{mark}</td>'
        rows += f'<tr>{m}<td valign="top" style="padding:0 0 10px 0;font-family:{FONT};font-size:16px;line-height:24px;color:#1F2937;">{inline(it, key)}</td></tr>'
    return f'<tr><td style="padding:0 0 8px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{rows}</table></td></tr>'

def button(label, code, key, kind=''):
    bg, fg = (B['warning'], '#111827') if kind == 'warn' else (B['primary'], '#FFFFFF')
    u = href(code, key); w = max(200, len(label) * 10 + 56)
    return (f'<tr><td align="left" style="padding:8px 0 24px 0;">'
      f'<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" href="{u}" style="height:48px;v-text-anchor:middle;width:{w}px;" arcsize="17%" stroke="f" fillcolor="{bg}"><w:anchorlock/><center style="color:{fg};font-family:Arial,Helvetica,sans-serif;font-size:16px;font-weight:bold;">{esc(label)}</center></v:roundrect><![endif]-->'
      f'<!--[if !mso]><!--><table role="presentation" cellpadding="0" cellspacing="0" border="0" class="btn-wrap"><tr><td align="center" bgcolor="{bg}" style="background-color:{bg};border-radius:8px;">'
      f'<a href="{u}" target="_blank" class="btn" style="display:inline-block;padding:14px 28px;font-family:{FONT};font-size:16px;line-height:20px;font-weight:bold;color:{fg};text-decoration:none;border-radius:8px;background-color:{bg};">{esc(label)}</a>'
      f'</td></tr></table><!--<![endif]--></td></tr>')

def callout(txt, key, kind):
    bar, bg = (B['warning'], '#FFFBEB') if kind == 'warn' else (B['primary'], '#EFF6FF')
    return (f'<tr><td style="padding:0 0 16px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            f'<td width="4" bgcolor="{bar}" style="background-color:{bar};font-size:0;line-height:0;">&nbsp;</td>'
            f'<td bgcolor="{bg}" style="background-color:{bg};padding:14px 16px;font-family:{FONT};font-size:15px;line-height:23px;color:#1F2937;">{inline(txt, key)}</td></tr></table></td></tr>')

def table(head, rows, key):
    th = ''.join(f'<td style="padding:10px 12px;font-family:{FONT};font-size:14px;line-height:20px;font-weight:bold;color:#FFFFFF;background-color:{B["primary_dark"]};" bgcolor="{B["primary_dark"]}">{esc(h)}</td>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td style="padding:10px 12px;font-family:{FONT};font-size:15px;line-height:22px;color:#1F2937;border-bottom:1px solid #E5E7EB;">{esc(c)}</td>' for c in r) + '</tr>' for r in rows)
    return f'<tr><td style="padding:0 0 16px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border:1px solid #E5E7EB;"><tr>{th}</tr>{tr}</table></td></tr>'

def render(e):
    key = e['key']; body = ''
    for b in e['blocks']:
        t = b[0]
        if t == 'p': body += P(b[1], key)
        elif t in ('ol', 'ul'): body += listing(b[1], key, t == 'ol')
        elif t == 'btn': body += button(b[1], b[2], key, b[3] if len(b) > 3 else '')
        elif t in ('tip', 'warn'): body += callout(b[1], key, t)
        elif t == 'table': body += table(b[1], b[2], key)
    if e['txn']:
        foot = (f'Email giao dịch từ Qranty. Cần hỗ trợ, trả lời email này hoặc gửi về <a href="mailto:{TOK["email_ho_tro"]}" style="color:#6B7280;text-decoration:underline;">{TOK["email_ho_tro"]}</a>.')
    else:
        foot = (f'Anh/chị nhận email này vì {{{{shop}}}} đang dùng gói Free của Qranty ({{{{subdomain}}}}.qranty.com). Cần hỗ trợ, trả lời email này hoặc gửi về <a href="mailto:{TOK["email_ho_tro"]}" style="color:#6B7280;text-decoration:underline;">{TOK["email_ho_tro"]}</a>.<br>'
                f'<a href="{{{{link_huy_nhan}}}}" style="color:#6B7280;text-decoration:underline;">Hủy nhận email</a>')
    pre = esc(tok(e['pre']))
    return f'''<!DOCTYPE html>
<html lang="vi" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Type" content="text/html; charset=UTF-8">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<meta name="x-apple-disable-message-reformatting">
<title>{esc(tok(e['subject']))}</title>
<!--[if mso]><xml><o:OfficeDocumentSettings><o:AllowPNG/><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml><![endif]-->
<style>
:root {{ color-scheme: light; supported-color-schemes: light; }}
body {{ margin:0; padding:0; width:100%!important; -webkit-text-size-adjust:100%; -ms-text-size-adjust:100%; }}
table {{ border-collapse:collapse; mso-table-lspace:0pt; mso-table-rspace:0pt; }}
img {{ border:0; outline:none; text-decoration:none; -ms-interpolation-mode:bicubic; }}
@media only screen and (max-width:620px) {{
  .wrap {{ width:100%!important; }}
  .pad {{ padding-left:20px!important; padding-right:20px!important; }}
  .btn-wrap, .btn-wrap td {{ width:100%!important; }}
  .btn {{ display:block!important; text-align:center!important; }}
}}
</style>
</head>
<body style="margin:0;padding:0;background-color:#F3F4F6;">
<!-- Mã email: {key} | Luồng: {e['flow']} | {esc(e['label'])} -->
<!-- Tiêu đề email: {esc(tok(e['subject']))} -->
<div style="display:none;font-size:1px;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;">{pre}{'&nbsp;&zwnj;' * 40}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#F3F4F6" style="background-color:#F3F4F6;"><tr><td align="center" style="padding:24px 12px;">
<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;background-color:#FFFFFF;border-radius:8px;" bgcolor="#FFFFFF">
<tr><td bgcolor="{B['primary']}" height="4" style="background-color:{B['primary']};height:4px;font-size:0;line-height:0;border-radius:8px 8px 0 0;">&nbsp;</td></tr>
<tr><td class="pad" style="padding:28px 40px 8px 40px;"><a href="https://qranty.com" target="_blank"><img src="{cfg['logo_url']}" width="{cfg['logo_width']}" alt="Qranty" style="display:block;width:{cfg['logo_width']}px;height:auto;font-family:{FONT};font-size:22px;font-weight:bold;color:{B['primary']};"></a></td></tr>
<tr><td class="pad" style="padding:20px 40px 16px 40px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
{body}
</table></td></tr>
<tr><td class="pad" style="padding:20px 40px 28px 40px;border-top:1px solid #E5E7EB;font-family:{FONT};font-size:12px;line-height:18px;color:#6B7280;">{foot}</td></tr>
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
'''

SAMPLE = {'name': 'Anh Minh', 'phone': '0917314687', 'shop': 'Điện Máy Minh Phát', 'subdomain': 'minhphat', 'link_dang_nhap': 'https://minhphat.qranty.com/login',
 'link_xac_thuc': 'https://minhphat.qranty.com/verify?token=mau', 'link_cai_dat': 'https://minhphat.qranty.com/settings', 'link_huy_nhan': 'https://qranty.com/huy-nhan?token=mau',
 'da_dung': '80', 'han_muc': '100', 'con_lai': '20', 'don_vi': 'sản phẩm', 'ten_module': 'Sản phẩm / Bảo hành', 'so_bao_hanh_kich_hoat': '12',
 'so_san_pham': '45', 'ten_san_pham': 'Tủ lạnh Inverter 300L', 'so_hoa_don': '8', 'so_phieu_sua': '5', 'so_ngay': '21', 'so_bh_sap_het_han': '7', 'so_chua_kich_hoat': '32'}
def fill(s, key=None):
    d = dict(SAMPLE)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: d.get(m.group(1), m.group(0)), s)

if __name__ == '__main__':
    out = os.path.join(HERE, 'templates', 'free-lifecycle'); os.makedirs(out, exist_ok=True)
    subj = {}
    for e in EMAILS:
        h = render(e)
        open(os.path.join(out, e['file'] + '.html'), 'w', encoding='utf-8').write(h)
        subj[e['key']] = {'file': e['file'] + '.html', 'tieu_de': tok(e['subject']), 'preheader': tok(e['pre']), 'luong': e['flow'], 'ten': e['label'], 'ghi_chu': e['draft']}
    json.dump(subj, open(os.path.join(HERE, 'subjects.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(len(EMAILS), 'file HTML ->', out)
    if '--preview' in sys.argv:
        pv = os.path.join(HERE, 'previews'); os.makedirs(pv, exist_ok=True)
        logo_local = 'file://' + os.path.join(HERE, 'assets', 'qranty-logo.png')
        for e in EMAILS:
            h = open(os.path.join(out, e['file'] + '.html'), encoding='utf-8').read().replace(cfg['logo_url'], logo_local)
            h = fill(h)
            badge = ''
            bar = (f'<div style="font-family:Arial,sans-serif;max-width:600px;margin:0 auto;padding:14px 12px 0 12px;font-size:13px;line-height:19px;color:#374151;">'
                   f'<div><b>{esc(e["label"])}</b>{badge}</div>'
                   f'<div style="margin-top:4px;"><b>Tiêu đề:</b> {esc(fill(tok(e["subject"])))}</div>'
                   f'<div><b>Preheader:</b> {esc(fill(tok(e["pre"])))}</div></div>')
            h = h.replace('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#F3F4F6"', bar + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#F3F4F6"', 1)
            open(os.path.join(pv, e['file'] + '.html'), 'w', encoding='utf-8').write(h)
