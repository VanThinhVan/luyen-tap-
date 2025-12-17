import unittest
from unittest.mock import patch
import requests 

def lay_thoi_tiet(thanh_pho):
    url = f"https://api.fake-weather.com/v1/{thanh_pho}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json() 
        else:
            return None
    except requests.exceptions.RequestException:
        return "Lỗi kết nối"

class TestUngDungThoiTiet(unittest.TestCase):

    @patch('requests.get') 
    def test_lay_thoi_tiet_thanh_cong(self, mock_get):
        mock_response = mock_get.return_value 
        mock_response.status_code = 200
        mock_response.json.return_value = {"city": "Hanoi", "temp": 25, "desc": "Nắng đẹp"}

        ket_qua = lay_thoi_tiet("Hanoi")

        self.assertEqual(ket_qua['temp'], 25)
        self.assertEqual(ket_qua['city'], "Hanoi")
        
        mock_get.assert_called_with("https://api.fake-weather.com/v1/Hanoi")
        
        print("\n Test thành công! Không có API thật nào bị gọi.")

    @patch('requests.get')
    def test_lay_thoi_tiet_that_bai(self, mock_get):
        mock_get.return_value.status_code = 404

        ket_qua = lay_thoi_tiet("Hanoi")

        self.assertIsNone(ket_qua)
        print(" Test lỗi 404 thành công!")

if __name__ == '__main__':
    unittest.main()