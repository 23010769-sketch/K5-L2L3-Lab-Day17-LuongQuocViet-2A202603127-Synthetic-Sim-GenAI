PY ?= python3
PACK ?= data/class_pack
T ?= road
V ?= v1
ROUTE ?= cached
INPUT ?=
export PYTHONUTF8=1

lab = $(PY) -m simkit --pack "$(PACK)"
check = $(PY) scripts/check_submission.py --pack "$(PACK)"

.PHONY: doctor data check-card preview compare-card filter kitti gallery normalize templates export qc verdict genai-import check-labels check-cvat check-genai check-qc check

doctor:          ## kiểm tra môi trường CPU
	$(PY) scripts/doctor.py --pack "$(PACK)"
data:            ## kiểm tra SHA1 và cấu trúc pack
	$(lab) data
check-card:      ## kiểm tra phiếu S-02
	$(lab) check-card
preview:         ## dựng overlay mask S-02
	$(lab) preview
compare-card:    ## so sánh tham số mô phỏng đã ghi
	$(lab) compare-card --route "$(ROUTE)"
filter:          ## xuất COCO từ instance mask
	$(lab) filter
kitti:           ## xuất triplet KITTI
	$(lab) kitti
gallery:         ## mở thư viện cục bộ (T=road|genai|qc)
	$(lab) gallery "$(T)" --version "$(V)"
normalize:       ## chuẩn hóa ZIP CVAT hoặc XML (T và INPUT)
	$(lab) normalize "$(T)" "$(INPUT)"
templates:       ## tạo mẫu Markdown và CSV còn thiếu
	$(lab) templates
export:          ## xuất v2 bằng cấu hình hiện tại
	$(lab) export
qc:              ## tạo mẫu V=v1|v2
	$(lab) qc "$(V)"
verdict:         ## ghi kết quả Release hoặc Hold
	$(lab) verdict "$(V)"
genai-import:    ## nhập ZIP sinh ảnh từ Colab (INPUT)
	$(lab) genai-import "$(INPUT)"
check-labels check-cvat check-genai check-qc:
	$(check) --section $(@:check-%=%)
check:           ## kiểm tra định dạng toàn bài
	$(check)
