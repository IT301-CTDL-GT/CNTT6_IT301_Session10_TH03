"""Bộ kiểm tra độc lập cho bài Sapo. Chạy bằng python kiem_tra.py."""

import os
import subprocess
import sys
import unittest

from mau_in import LinkedStack, add_template, check_template, is_balanced, make_templates


class SapoTests(unittest.TestCase):
    def test_linked_stack_operations_and_empty_errors(self):
        stack = LinkedStack()
        with self.assertRaisesRegex(IndexError, "ngăn xếp rỗng"):
            stack.pop()
        with self.assertRaisesRegex(IndexError, "ngăn xếp rỗng"):
            stack.peek()
        for value in ("A", "B", "C"):
            stack.push(value)
        self.assertEqual((stack.size(), stack.peek()), (3, "C"))
        self.assertEqual([stack.pop(), stack.pop(), stack.pop()], ["C", "B", "A"])
        self.assertTrue(stack.is_empty())

    def test_mismatch_and_first_error_positions(self):
        cases = {
            "Tổng: {tong_tien": "Vị trí 7: dấu '{' chưa được đóng",
            "Giảm (10%]": "Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6",
            "Phí ship)": "Vị trí 9: dấu ')' không có dấu mở",
            "([)]": "Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2",
            "{[(": "Vị trí 3: dấu '(' chưa được đóng",
            "a)(": "Vị trí 2: dấu ')' không có dấu mở",
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(check_template(text), expected)
                self.assertEqual(is_balanced(text), expected is None)

    def test_quoted_text_is_ignored_and_unclosed_quote_is_reported(self):
        cases = {
            'Lời cảm ơn "hẹn gặp lại': "Vị trí 12: dấu nháy kép chưa được đóng",
            '"{" "}"': None,
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(check_template(text), expected)
                self.assertEqual(is_balanced(text), expected is None)

    def test_add_strips_and_rejects_bad_templates(self):
        templates = make_templates()
        self.assertEqual(
            add_template(templates, "  Mã: {ma_don}  "),
            "Mã: {ma_don}",
        )
        self.assertEqual(len(templates), 4)
        for invalid in ("", "   ", "x" * 201):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    add_template(templates, invalid)
        with self.assertRaisesRegex(ValueError, "Vị trí 6"):
            add_template(templates, "Hạn: {han")
        self.assertEqual(len(templates), 4)

    def test_menu_handles_invalid_values_and_features(self):
        inputs = [
            "1", "3", "2", "Tổng: {tong_tien", "3", "2", "Giảm (10%]",
            "3", "1", "Phí ship)", "3", "2", '"(in nguyên văn" [ma_km]',
            "3", "2", "Lời cảm ơn \"hẹn gặp lại", "3", "x", "2",
            "Mã: {ma_don}", "2", "Hạn: {han", "2", "   ", "1", "x", "4",
        ]
        result = subprocess.run(
            [sys.executable, "main.py"],
            input="\n".join(inputs) + "\n",
            text=True,
            capture_output=True,
            encoding="utf-8",
            env=dict(os.environ, PYTHONIOENCODING="utf-8"),
            timeout=10,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        output = result.stdout
        for message in (
            "1. Khách: {ten_khach} - Đơn [ma_don]",
            "Vị trí 7: dấu '{' chưa được đóng",
            "Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6",
            "Không hợp lệ",
            "Hợp lệ",
            "Vị trí 12: dấu nháy kép chưa được đóng",
            "Lựa chọn không hợp lệ.",
            "Đã thêm mẫu 4.",
            "Lỗi: Vị trí 6: dấu '{' chưa được đóng",
            "Lỗi: Mẫu in phải có từ 1 đến 200 ký tự",
            "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.",
            "Đã lưu các mẫu in. Tạm biệt!",
        ):
            self.assertIn(message, output)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(SapoTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(not result.wasSuccessful())
