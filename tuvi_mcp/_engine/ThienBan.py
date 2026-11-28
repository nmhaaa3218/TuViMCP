# -*- coding: utf-8 -*-
"""
(c) 2026 nmhaaa3218 <manh.ha.3218@gmail.com>
"""
import time

from .._lunar_calendar.util.VnCalendarUtil import jdFromDate
from .AmDuong import (
    canChiNgay,
    diaChi,
    ngayThangNam,
    ngayThangNamCanChi,
    nguHanh,
    nguHanhNapAm,
    sinhKhac,
    thienCan,
    timCuc,
)


class lapThienBan(object):
    def __init__(self, nn, tt, nnnn, gioSinh, gioiTinh, ten, diaBan,
                 duongLich=True, timeZone=7, thangNhuan=False, leapMonthMode="current"):
        super(lapThienBan, self).__init__()
        from .._input import resolve_effective_lunar_month

        self.gioiTinh = 1 if gioiTinh == 1 else -1
        self.namNu = "Nam" if gioiTinh == 1 else "Nữ"

        chiGioSinh = diaChi[gioSinh]
        self.ten = ten
        self.timeZone = timeZone
        self.today = time.strftime("%d/%m/%Y")

        if duongLich is False:
            from .._lunar_calendar.util.VnCalendarUtil import lunar_to_solar_vn
            self.thangNhuan = 1 if thangNhuan else 0
            s_date = lunar_to_solar_vn(nn, tt, nnnn, self.thangNhuan, time_zone=float(timeZone))
            self.ngayAm, self.thangAm, self.namAm = nn, tt, nnnn
            self.ngayDuong, self.thangDuong, self.namDuong = (
                s_date[0], s_date[1], s_date[2]
            )
            jd = jdFromDate(self.ngayDuong, self.thangDuong, self.namDuong)
        else:
            self.ngayDuong, self.thangDuong, self.namDuong = nn, tt, nnnn
            self.ngayAm, self.thangAm, self.namAm, self.thangNhuan = \
                ngayThangNam(self.ngayDuong, self.thangDuong, self.namDuong,
                             True, self.timeZone)
            jd = jdFromDate(nn, tt, nnnn)

        self.thangAnSao = resolve_effective_lunar_month(
            self.ngayAm, self.thangAm, bool(self.thangNhuan), leapMonthMode
        )

        canGioSinh = ((jd - 1) * 2 % 10 + gioSinh) % 10
        if canGioSinh == 0:
            canGioSinh = 10
        self.chiGioSinh = chiGioSinh
        self.canGioSinh = canGioSinh
        self.gioSinh = "{} {}".format(thienCan[canGioSinh]['tenCan'],
                                      chiGioSinh['tenChi'])

        self.canThang, self.canNam, self.chiNam = \
            ngayThangNamCanChi(self.ngayAm, self.thangAm,
                               self.namAm, False, self.timeZone)
        self.chiThang = self.thangAm
        self.canThangTen = thienCan[self.canThang]['tenCan']
        self.canNamTen = thienCan[self.canNam]['tenCan']
        self.chiThangTen = diaChi[(self.thangAm + 1) % 12 + 1]['tenChi']
        self.chiNamTen = diaChi[self.chiNam]['tenChi']

        # ngayDuong is always solar after the assignment above
        self.canNgay, self.chiNgay = canChiNgay(
            self.ngayDuong, self.thangDuong, self.namDuong,
            True, timeZone)
        self.canNgayTen = thienCan[self.canNgay]['tenCan']
        self.chiNgayTen = diaChi[self.chiNgay]['tenChi']

        cungAmDuong = 1 if (diaBan.cungMenh % 2 == 1) else -1
        namSinhAmDuong = 1 if (self.chiNam % 2 == 1) else -1
        self.amDuongNamSinh = "Dương" if (self.chiNam % 2 == 1) else "Âm"
        if (cungAmDuong * namSinhAmDuong == 1):
            self.amDuongMenh = "Âm dương thuận lý"
        else:
            self.amDuongMenh = "Âm dương nghịch lý"

        cuc = timCuc(diaBan.cungMenh, self.canNam)
        self.hanhCuc = nguHanh(cuc)['id']
        self.tenCuc = nguHanh(cuc)['tenCuc']

        self.menhChu = diaChi[diaBan.cungMenh]['menhChu']
        self.thanChu = diaChi[self.chiNam]['thanChu']

        self.menh = nguHanhNapAm(self.chiNam, self.canNam)
        menhId = nguHanh(self.menh)['id']
        menhCuc = sinhKhac(menhId, self.hanhCuc)
        if menhCuc == 1:
            self.sinhKhac = "Mệnh sinh Cục"
        elif menhCuc == -1:
            self.sinhKhac = "Mệnh khắc Cục"
        elif menhCuc == -1j:
            self.sinhKhac = "Cục khắc Mệnh"
        elif menhCuc == 1j:
            self.sinhKhac = "Cục sinh Mệnh"
        else:
            self.sinhKhac = "Mệnh Cục bình hòa"

        self.banMenh = nguHanhNapAm(self.chiNam, self.canNam, True)
