# -*- coding: utf-8 -*-
# Nội dung 19 email. Token [[...]] = lấy từ config.json lúc dựng. {{...}} = biến cá nhân hóa, giữ nguyên.
# Khối: ('p',txt) ('ol',[..]) ('ul',[..]) ('btn',nhãn,url) ('tip',txt) ('warn',txt) ('table',...) ('plain',txt) ('rawsig',txt)
# Inline: **đậm**, [chữ](url). url: LOGIN, SETTINGS, VERIFY, ZALO, ZALO_HAU, mailto:...

SIGN = ('p', 'Đội ngũ Qranty')
ZALO_TXT = '[Zalo Qranty](ZALO)'

EMAILS = []
def E(key, file, flow, subject, pre, blocks, draft=None, txn=False, label=''):
    EMAILS.append(dict(key=key, file=file, flow=flow, subject=subject, pre=pre, blocks=blocks, draft=draft, txn=txn, label=label))

# ---------- V ----------
E('v1','v1-xac-thuc','V','{{ten}} ơi, còn 1 bước để mở cửa hàng {{cua_hang}} trên Qranty',
  'Xác thực email trong 1 phút để bắt đầu tạo bảo hành điện tử.', [
  ('p','Chào {{ten}},'),
  ('p','Cảm ơn anh/chị đã đăng ký Qranty cho {{cua_hang}}. Tài khoản của anh/chị đã được tạo tại {{subdomain}}.qranty.com nhưng chưa được xác thực email.'),
  ('p','Chỉ cần bấm nút dưới đây là xong:'),
  ('btn','Xác thực email','VERIFY'),
  ('p','Sau khi xác thực, anh/chị có thể dùng ngay gói Free, miễn phí trọn đời: [[free_san_pham]] sản phẩm kèm phiếu bảo hành điện tử và mã QR, khách hàng không giới hạn.'),
  ('p','Link có hiệu lực trong 24 giờ. Nếu anh/chị không đăng ký tài khoản này, vui lòng bỏ qua email.'),
  SIGN], txn=True, label='V1 - Còn 1 bước để mở cửa hàng')

E('v2','v2-sap-bi-xoa','V','Tài khoản {{subdomain}}.qranty.com sẽ bị xóa sau 12 giờ',
  'Xác thực ngay để giữ lại tên miền và dữ liệu cửa hàng.', [
  ('p','Chào {{ten}},'),
  ('p','Tài khoản Qranty của {{cua_hang}} vẫn chưa được xác thực. Theo quy định, tài khoản chưa xác thực sau 72 giờ sẽ bị xóa cùng toàn bộ dữ liệu, và tên miền {{subdomain}} sẽ được giải phóng cho người khác.'),
  ('p','Còn khoảng 12 giờ để giữ lại tài khoản:'),
  ('btn','Xác thực ngay','VERIFY','warn'),
  ('p','Nếu không nhận được email hoặc gặp lỗi, anh/chị nhắn [Zalo Qranty](ZALO), đội ngũ Qranty sẽ hỗ trợ trực tiếp.'),
  SIGN], txn=True, label='V2 - Tài khoản sắp bị xóa')

# ---------- A ----------
E('a1','a1-chao-mung','A','Chào mừng {{cua_hang}} đến với Qranty - bắt đầu trong 3 bước',
  'Từ phiếu bảo hành giấy sang bảo hành điện tử bằng mã QR.', [
  ('p','Chào {{ten}},'),
  ('p','Tài khoản {{subdomain}}.qranty.com đã sẵn sàng. Từ nay, mỗi sản phẩm của cửa hàng có một phiếu bảo hành điện tử và mã QR riêng. Khách chỉ cần quét mã để kích hoạt, không cần phiếu giấy, cửa hàng tra cứu được ngay khi khách quay lại.'),
  ('p','Bắt đầu với 3 bước:'),
  ('ol',['**Tạo danh mục sản phẩm** - khai báo dòng sản phẩm và số ngày bảo hành.',
        '**Nhập hàng vào kho** - mỗi sản phẩm có serial sẽ tự có phiếu bảo hành và mã QR.',
        '**Kích hoạt bảo hành** - khách quét QR khi mua, hoặc nhân viên kích hoạt giúp.']),
  ('btn','Đăng nhập và tạo danh mục đầu tiên','LOGIN'),
  ('p','Muốn xem thử trước? Lần đăng nhập đầu, Qranty sẽ hỏi anh/chị có muốn tạo dữ liệu mẫu không. Chọn "Có" để xem một cửa hàng đã chạy trông thế nào.'),
  ('p','Gói Free của anh/chị miễn phí trọn đời: [[free_danh_muc]] danh mục, [[free_san_pham]] sản phẩm, khách hàng không giới hạn, kèm [[free_hoa_don]] hóa đơn bán hàng và [[free_phieu_sua]] phiếu sửa chữa để dùng thử.'),
  ('p','Cần hỗ trợ, anh/chị nhắn [Zalo Qranty](ZALO).'),
  SIGN], label='A1 - Chào mừng')

E('a2','a2-tao-danh-muc','A','2 phút để tạo danh mục sản phẩm đầu tiên',
  'Danh mục quyết định số ngày bảo hành cho mọi sản phẩm bên trong.', [
  ('p','Chào {{ten}},'),
  ('p','Danh mục là "khuôn" cho một dòng sản phẩm, ví dụ "Tủ lạnh Inverter 300L". Anh/chị khai báo một lần tên, model, SKU và số ngày bảo hành, rồi mọi sản phẩm nhập vào danh mục đó sẽ dùng chung thông tin này.'),
  ('p','Cách làm:'),
  ('ol',['Vào Danh mục sản phẩm, bấm Tạo mới.','Nhập tên, model và số ngày bảo hành. SKU có thể để hệ thống tự sinh.','Lưu lại.']),
  ('btn','Tạo danh mục','LOGIN'),
  ('tip','**Mẹo:** nếu cửa hàng có điều khoản bảo hành riêng (không bảo hành rơi vỡ, vào nước...), vào Cài đặt → Bộ điều khoản bảo hành để soạn và gắn vào danh mục. Khách sẽ xem và đồng ý điều khoản khi kích hoạt.'),
  SIGN], label='A2 - Tạo danh mục đầu tiên')

E('a3','a3-nhap-kho','A','Nhập sản phẩm vào kho - mỗi sản phẩm tự có mã QR bảo hành',
  'Nhập lẻ, theo lô, hoặc import Excel. Lưu ý giới hạn gói Free.', [
  ('p','Chào {{ten}},'),
  ('p','Anh/chị đã có danh mục. Bước tiếp theo là nhập sản phẩm có serial vào kho. Mỗi sản phẩm nhập vào sẽ tự có phiếu bảo hành điện tử và mã QR, sẵn sàng để in và dán.'),
  ('p','3 cách nhập:'),
  ('ul',['**Nhập lẻ:** quét hoặc gõ serial từng sản phẩm.','**Nhập theo lô:** dán danh sách serial của cả lô hàng.','**Import Excel:** phù hợp khi có sẵn danh sách. File có lỗi ở bất kỳ dòng nào thì cả file sẽ không được nhập, nên hãy kiểm tra serial trùng trước khi tải lên.']),
  ('btn','Nhập sản phẩm','LOGIN'),
  ('warn','**Lưu ý:** gói Free cho tối đa [[free_san_pham]] sản phẩm. Nếu nhập một lô lớn hơn số chỗ còn lại, cả lô sẽ bị từ chối. Anh/chị nên nhập thử một phần hàng đang bán chạy để làm quen. Khi cần nhập cả kho, gói Startup cho [[startup_san_pham]] sản phẩm với giá [[gia_startup]] (chưa VAT).'),
  SIGN], label='A3 - Nhập hàng vào kho')

E('a4','a4-in-qr','A','{{so_san_pham}} sản phẩm đã có mã QR - giờ đến lượt khách hàng',
  'In QR, dán lên sản phẩm, khách tự kích hoạt bảo hành khi mua.', [
  ('p','Chào {{ten}},'),
  ('p','Kho của {{cua_hang}} đã có {{so_san_pham}} sản phẩm với mã QR bảo hành, nhưng chưa có bảo hành nào được kích hoạt. Đây là bước biến Qranty thành bảo hành điện tử thật sự.'),
  ('ol',['Vào Mã QR, chọn sản phẩm và xuất PDF để in.','Dán tem QR lên sản phẩm hoặc hộp.','Khi bán, khách quét mã, nhập họ tên và số điện thoại, đồng ý điều khoản. Bảo hành bắt đầu tính từ lúc đó.']),
  ('p','Khách không tiện quét? Nhân viên có thể kích hoạt giúp ngay trong trang quản lý, chỉ cần tên và số điện thoại khách.'),
  ('btn','In mã QR','LOGIN'),
  SIGN], label='A4 - In mã QR và kích hoạt bảo hành đầu tiên')

E('a5','a5-khach-dau-tien','A','Khách hàng đầu tiên vừa tự kích hoạt bảo hành tại {{cua_hang}}',
  'Bước tiếp theo: gửi tin xác nhận qua Zalo cho khách.', [
  ('p','Chào {{ten}},'),
  ('p','Khách hàng vừa quét mã QR và tự kích hoạt bảo hành cho {{ten_san_pham}}. Từ giờ, thông tin bảo hành của khách được lưu trên Qranty: khách tra cứu được bất cứ lúc nào, cửa hàng không cần giữ phiếu giấy.'),
  ('p','Bước tiếp theo nên làm: kết nối Zalo OA của cửa hàng. Mỗi khi khách kích hoạt bảo hành, Qranty sẽ tự gửi tin nhắn Zalo (ZNS) xác nhận cho khách, mang tên cửa hàng anh/chị.'),
  ('btn','Kết nối Zalo OA','SETTINGS'),
  ('p','Anh/chị cũng có thể chọn thông tin nào hiển thị trên trang bảo hành khách nhìn thấy (logo, địa chỉ, website cửa hàng) trong Cài đặt.'),
  SIGN], label='A5 - Khách đầu tiên tự kích hoạt bảo hành')

E('a6','a6-dung-thu','A','Gói Free của {{cua_hang}} còn 2 công cụ chưa dùng tới',
  '[[free_hoa_don]] hóa đơn bán hàng và [[free_phieu_sua]] phiếu sửa chữa để thử miễn phí.', [
  ('p','Chào {{ten}},'),
  ('p','Ngoài bảo hành, gói Free còn cho anh/chị dùng thử 2 công cụ giúp gom việc của cửa hàng về một chỗ:'),
  ('ul',['**Bán hàng ([[free_hoa_don]] hóa đơn):** lập hóa đơn, chọn sản phẩm theo serial, bật "kích hoạt bảo hành" để bảo hành tự bắt đầu ngay khi bán. Có ghi nợ và in hóa đơn (hỗ trợ hóa đơn khổ 80mm, 57mm, A4, A5).',
        '**Sửa chữa ([[free_phieu_sua]] phiếu):** tiếp nhận máy, báo giá, cập nhật tiến độ và gửi link để khách tự theo dõi tình trạng máy. Hệ thống tự kiểm tra máy còn bảo hành hay không.']),
  ('btn','Lập hóa đơn đầu tiên','LOGIN'),
  ('tip','**Mẹo:** tải app Qranty trên điện thoại để nhận thông báo khi bảo hành sắp hết hạn (trước 30, 7 và 1 ngày) và báo cáo doanh thu mỗi ngày.'),
  SIGN], label='A6 - Dùng thử Bán hàng và Sửa chữa (chưa dùng cả hai)')

E('a6b','a6b-gioi-thieu-sua-chua','A','{{cua_hang}} đã lập {{so_hoa_don}} hóa đơn - thử luôn Sửa chữa',
  '[[free_phieu_sua]] phiếu sửa chữa miễn phí trong gói Free.', [
  ('p','Chào {{ten}},'),
  ('p','{{cua_hang}} đã lập {{so_hoa_don}} hóa đơn bán hàng trên Qranty, bảo hành được kích hoạt ngay khi bán. Khi khách mang máy quay lại, anh/chị có thể tiếp nhận ngay trên Qranty bằng Sửa chữa:'),
  ('ul',['Tạo phiếu tiếp nhận, hệ thống tự kiểm tra máy còn bảo hành hay không.','Báo giá, cập nhật tiến độ, in biên nhận.','Gửi link để khách tự theo dõi tình trạng máy, đỡ phải nghe điện thoại hỏi.']),
  ('p','Gói Free có sẵn [[free_phieu_sua]] phiếu sửa chữa để dùng thử.'),
  ('btn','Tạo phiếu sửa chữa đầu tiên','LOGIN'),
  SIGN], label='A6b - Đã dùng Bán hàng, giới thiệu Sửa chữa')

E('a6c','a6c-gioi-thieu-ban-hang','A','{{cua_hang}} đã tiếp nhận {{so_phieu_sua}} máy sửa - thử luôn Bán hàng',
  '[[free_hoa_don]] hóa đơn miễn phí, kích hoạt bảo hành ngay khi bán.', [
  ('p','Chào {{ten}},'),
  ('p','{{cua_hang}} đã tiếp nhận {{so_phieu_sua}} máy sửa trên Qranty. Ở khâu bán hàng, tính năng Bán hàng giúp gom việc bán và bảo hành về một chỗ:'),
  ('ul',['Lập hóa đơn, chọn sản phẩm theo serial trong kho.','Bật "kích hoạt bảo hành" để bảo hành bắt đầu ngay khi bán, không cần khách quét QR.','Ghi nợ cho khách, in hóa đơn khổ 80mm.']),
  ('p','Gói Free có sẵn [[free_hoa_don]] hóa đơn để dùng thử.'),
  ('btn','Lập hóa đơn đầu tiên','LOGIN'),
  SIGN], label='A6c - Đã dùng Sửa chữa, giới thiệu Bán hàng')

# ---------- B ----------
E('b1','b1-sap-cham-han-muc','B','{{cua_hang}} đã dùng {{da_dung}}/{{han_muc}} {{don_vi}} của gói Free',
  'Còn {{con_lai}} {{don_vi}}. Xem cách nâng cấp trước khi bị gián đoạn.', [
  ('p','Chào {{ten}},'),
  ('p','Cửa hàng đang dùng Qranty đều tay. Đây là mức sử dụng hiện tại:'),
  ('table',['Tính năng','Đã dùng','Hạn mức Free','Còn lại'],[['{{ten_module}}','{{da_dung}}','{{han_muc}}','{{con_lai}}']]),
  ('p','Khi dùng hết, hệ thống sẽ không cho tạo thêm {{don_vi}} mới. Với sản phẩm, một lô nhập lớn hơn số chỗ còn lại sẽ bị từ chối toàn bộ.'),
  ('p','Đến nay, {{cua_hang}} đã có {{so_bao_hanh_kich_hoat}} bảo hành điện tử đang hiệu lực trên Qranty.'),
  ('p','**Gói Startup - [[gia_startup]] (chưa VAT), khoảng [[startup_moi_ngay]] mỗi ngày:**'),
  ('ul',['[[startup_san_pham]] sản phẩm và bảo hành, [[startup_danh_muc]] danh mục','Hóa đơn bán hàng và phiếu sửa chữa không giới hạn','Mở thêm quản lý linh kiện','[[startup_tai_khoan]] tài khoản, mời thêm 2 nhân viên']),
  ('btn','Nhắn Zalo tư vấn gói','ZALO'),
  ('p','Hoặc trả lời email này, hay gửi về [[email_ho_tro]].'),
  SIGN], label='B1 - Sắp chạm hạn mức')

E('b2','b2-cham-han-muc','B','{{cua_hang}} đã dùng hết {{han_muc}} {{don_vi}} của gói Free',
  'Dữ liệu vẫn an toàn. Nâng cấp để tạo thêm.', [
  ('p','Chào {{ten}},'),
  ('p','{{cua_hang}} đã dùng hết {{han_muc}} {{don_vi}} của gói Free.'),
  ('p','**Những gì vẫn hoạt động bình thường:**'),
  ('ul',['Toàn bộ dữ liệu đã tạo được giữ nguyên.','Khách vẫn quét QR để xem và kích hoạt bảo hành cho sản phẩm đã có trong kho.','Các tính năng khác chưa chạm hạn mức vẫn dùng như cũ.']),
  ('p','**Những gì tạm dừng:** tạo thêm {{don_vi}} mới.'),
  ('p','Nâng cấp lên Startup ([[gia_startup]], chưa VAT) để tạo tiếp ngay trong ngày:'),
  ('btn','Nhắn Zalo để nâng cấp','ZALO'),
  SIGN], label='B2 - Đã chạm hạn mức')

E('b3','b3-sales-goi','B','{{ten}}, Qranty có thể giúp gì để {{cua_hang}} tiếp tục?',
  'Em gọi tư vấn 10 phút để chọn gói hợp với cửa hàng.', [
  ('p','Chào {{ten}},'),
  ('p','Em là Hậu từ Qranty. Em thấy {{cua_hang}} đã dùng hết {{don_vi}} của gói Free mấy hôm nay. Nếu anh/chị đang cân nhắc giữa Startup và Plus, hay muốn biết gói nào hợp với số lượng hàng của cửa hàng, em gọi tư vấn 10 phút được không ạ?'),
  ('btn','Chọn giờ gọi qua Zalo','ZALO_HAU'),
  ('p','Hậu - Qranty | [[hau_phone]] (Phone/Zalo)')],
  label='B3 - Sales gọi điện')

# ---------- C ----------
C1_COMMON_TAIL = [
  ('p','Giá [[gia_startup]] (chưa VAT). Cửa hàng đông người hơn có gói Plus: [[plus_tai_khoan]] tài khoản, [[plus_san_pham]] sản phẩm, [[gia_plus]] (chưa VAT).'),
  ('btn','Nhắn Zalo để được tư vấn','ZALO'),
  SIGN]
LK = '**Quản lý linh kiện:** theo dõi tồn kho linh kiện, phiếu nhập xuất và công nợ nhà cung cấp, gắn thẳng vào phiếu sửa chữa.'
NV1 = '**Mời thêm 2 nhân viên** (tổng [[startup_tai_khoan]] tài khoản), mỗi người một vai trò có sẵn: Bán hàng, Thủ kho, Kỹ thuật, hoặc tự tạo vai trò riêng.'
NV2 = '**Giới hạn quyền theo từng việc:** nhân viên bán hàng kích hoạt được bảo hành nhưng không xóa được; thủ kho nhập hàng nhưng không xem tài chính.'
BH = 'Bán hàng và sửa chữa không giới hạn, [[startup_san_pham]] sản phẩm.'
E('c1','c1-cho-ca-cua-hang','C','{{cua_hang}} đang làm bảo hành một mình trên Qranty?',
  'Gói Startup cho thêm 2 nhân viên, phân quyền theo vai trò.', [
  ('p','Chào {{ten}},'),
  ('p','Trong {{so_ngay}} ngày qua, {{cua_hang}} đã kích hoạt {{so_bao_hanh_kich_hoat}} bảo hành điện tử trên Qranty. Hiện tài khoản Free chỉ có một người dùng, nên mọi việc nhập kho, kích hoạt hay tiếp nhận sửa chữa đều phải qua anh/chị.'),
  ('p','Với gói Startup, anh/chị có thể:'),
  ('ul',[NV1,NV2,LK,BH])]+C1_COMMON_TAIL, label='C1 - Cho cả cửa hàng cùng dùng Qranty (nhấn mạnh nhân viên)')

E('c1-linh-kien','c1-linh-kien','C','{{cua_hang}} đã tiếp nhận {{so_phieu_sua}} máy sửa - quản lý linh kiện đi kèm',
  'Gói Startup cho thêm 2 nhân viên, phân quyền theo vai trò.', [
  ('p','Chào {{ten}},'),
  ('p','Trong {{so_ngay}} ngày qua, {{cua_hang}} đã kích hoạt {{so_bao_hanh_kich_hoat}} bảo hành điện tử trên Qranty. Hiện tài khoản Free chỉ có một người dùng, nên mọi việc nhập kho, kích hoạt hay tiếp nhận sửa chữa đều phải qua anh/chị.'),
  ('p','Với gói Startup, anh/chị có thể:'),
  ('ul',[LK,NV1,NV2,BH])]+C1_COMMON_TAIL,
  draft='Biến thể theo tài liệu: đổi tiêu đề, đưa ý "Quản lý linh kiện" lên đầu danh sách. Preheader giữ nguyên bản C1.', label='C1 - Biến thể cho cửa hàng đã dùng Sửa chữa (nhấn mạnh linh kiện)')

# ---------- D ----------
E('d1-het-han','d1-sap-het-han','D','{{so_bh_sap_het_han}} bảo hành của {{cua_hang}} sắp hết hạn trong 30 ngày tới',
  'Cơ hội liên hệ lại khách: gia hạn, kiểm tra máy, hoặc giới thiệu sản phẩm mới.', [
  ('p','Chào {{ten}},'),
  ('p','Có {{so_bh_sap_het_han}} khách hàng của {{cua_hang}} sắp hết bảo hành trong 30 ngày tới. Đây là lúc tốt để liên hệ lại: mời kiểm tra máy miễn phí trước khi hết hạn, hoặc giới thiệu gói gia hạn, sản phẩm mới.'),
  ('p','Danh sách khách, số điện thoại và ngày hết hạn đã có sẵn trên Qranty.'),
  ('btn','Xem danh sách sắp hết hạn','LOGIN'),
  SIGN], label='D1 - Trường hợp 1: có bảo hành sắp hết hạn')

E('d1-chua-kich-hoat','d1-chua-kich-hoat','D','{{so_chua_kich_hoat}} sản phẩm trong kho {{cua_hang}} chưa được kích hoạt bảo hành',
  'Sản phẩm đã có mã QR, chỉ còn bước in và dán để khách kích hoạt.', [
  ('p','Chào {{ten}},'),
  ('p','Kho của {{cua_hang}} đang có {{so_chua_kich_hoat}} sản phẩm chưa được kích hoạt bảo hành. Mỗi sản phẩm đã có sẵn mã QR: chỉ cần in và dán lên sản phẩm hoặc hộp, khách quét mã khi mua là bảo hành bắt đầu tính.'),
  ('p','Khách không tiện quét? Nhân viên có thể kích hoạt giúp ngay trong trang quản lý, chỉ cần tên và số điện thoại khách.'),
  ('btn','In mã QR','LOGIN'),
  SIGN],
  label='D1 - Trường hợp 2: có sản phẩm chưa kích hoạt')

E('d1-meo','d1-meo','D','Mẹo: kích hoạt bảo hành ngay khi bán bằng Bán hàng trên Qranty',
  'Bảo hành bắt đầu ngay khi lập hóa đơn, không cần khách quét QR.', [
  ('p','Chào {{ten}},'),
  ('p','Một mẹo nhỏ cho {{cua_hang}}: khi lập hóa đơn trong Bán hàng, bật "kích hoạt bảo hành" để bảo hành bắt đầu ngay khi bán, không cần khách quét QR.'),
  ('p','Gói Free có sẵn [[free_hoa_don]] hóa đơn để dùng thử, có ghi nợ và in hóa đơn khổ 80mm, 57mm, A4, A5.'),
  ('btn','Lập hóa đơn đầu tiên','LOGIN'),
  SIGN],
  label='D1 - Trường hợp 3: mẹo sử dụng')

E('d2','d2-xin-phan-hoi','D','{{ten}}, Qranty có chỗ nào chưa hợp với {{cua_hang}}?',
  'Một câu trả lời giúp đội ngũ Qranty làm tốt hơn.', [
  ('p','Chào {{ten}},'),
  ('p','Đã 3 tuần {{cua_hang}} chưa quay lại Qranty. Nếu có chỗ nào chưa tiện, rất mong anh/chị cho đội ngũ biết, chỉ cần trả lời email này một dòng:'),
  ('ul',['Chưa có thời gian thiết lập','Khó dùng ở bước nào đó','Thiếu tính năng cửa hàng cần','Khách hàng chưa quen quét QR','Lý do khác']),
  ('p','Nếu cần, đội ngũ Qranty có thể gọi hướng dẫn thiết lập 15 phút, miễn phí: [Nhắn Zalo](ZALO)'),
  ('p','Dữ liệu cửa hàng vẫn được giữ nguyên trên gói Free. Anh/chị quay lại lúc nào cũng được.'),
  SIGN], label='D2 - Xin phản hồi')
