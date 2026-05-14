# Cấu trúc thư mục dự kiến
* `src`
	+ `components`
		- `SânThểThao.js`
		- `LịchTrống.js`
		- `ĐặtLịch.js`
	+ `pages`
		- `TrangChủ.js`
		- `DanhSáchSân.js`
		- `LịchSân.js`
	+ `api`
		- `sânThểThao.js`
		- `lịchTrống.js`
		- `đặtLịch.js`
	+ `utils`
		- `database.js`
		- `auth.js`
* `public`
	+ `index.html`
* `config`
	+ `database.json`
	+ `auth.json`

# Công nghệ (Tech Stack) sử dụng
* Frontend: ReactJS, CSS, HTML
* Backend: NodeJS, ExpressJS
* Database: MongoDB
* API: RESTful API
* Responsive: CSS Media Queries

# Thiết kế Database hoặc API cơ bản
## Database
* `sân_thể_thao` collection
	+ `_id` (ObjectId)
	+ `tên_sân` (String)
	+ `địa_chỉ` (String)
	+ `loại_sân` (String)
* `lịch_trống` collection
	+ `_id` (ObjectId)
	+ `sân_thể_thao_id` (ObjectId)
	+ `ngày` (Date)
	+ `giờ` (String)
* `đặt_lịch` collection
	+ `_id` (ObjectId)
	+ `sân_thể_thao_id` (ObjectId)
	+ `ngày` (Date)
	+ `giờ` (String)
	+ `trạng_thái` (String)

## API
* `GET /api/sân-thể-thao`: Lấy danh sách sân thể thao
* `GET /api/lịch-trống/:sânThểThaoId`: Lấy lịch trống của sân thể thao
* `POST /api/đặt-lịch`: Đặt lịch sân thể thao
* `GET /api/đặt-lịch/:đặtLịchId`: Lấy thông tin đặt lịch sân thể thao
* `PUT /api/đặt-lịch/:đặtLịchId`: Cập nhật trạng thái đặt lịch sân thể thao