import unittest
import sys
import traceback

from sum_function import add

class TestAdd(unittest.TestCase):
    def test_ints(self):
        self.assertEqual(add(1, 2), 3)

    def test_floats(self):
        self.assertAlmostEqual(add(1.5, 2.3), 3.8)

    def test_negative(self):
        self.assertEqual(add(-1, 1), 0)

    def test_type_error(self):
        with self.assertRaises(TypeError):
            add("1", 2)

if __name__ == "__main__":
    try:
        # 使用 unittest 运行测试，verbosity=2 可见详细输出
        unittest.main(verbosity=2)
    except Exception as e:
        traceback.print_exc()
        print("测试运行中出现异常:", e)
        sys.exit(1)
