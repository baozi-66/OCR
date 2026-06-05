# -*- coding: utf-8 -*-
import os
from paddleocr import PaddleOCR

def run_ocr(image_path):
    """
    在 CPU 上运行 PaddleOCR 识别图片中的文字
    :param image_path: 图片文件路径（支持 .jpg, .png 等）
    """
    if not os.path.exists(image_path):
        print(f"错误：图片文件不存在 - {image_path}")
        return

    # 初始化 PaddleOCR 模型，明确指定使用 CPU
    # use_angle_cls: 是否使用方向分类器（提升倾斜文字识别效果）
    # lang: 语言，'ch' 表示中英文混合，也可选 'en' 等
    ocr = PaddleOCR(use_angle_cls=True, lang='ch', use_gpu=False)

    print(f"正在识别图片: {image_path}")
    result = ocr.ocr(image_path, cls=True)

    # 打印识别结果
    if not result or not result[0]:
        print("未识别到任何文字。")
        return

    print("\n识别结果如下（文本框坐标 + 文字 + 置信度）：")
    for idx, line in enumerate(result[0]):
        # line 格式: [ [[x1,y1], [x2,y2], [x3,y3], [x4,y4]], (text, confidence) ]
        box = line[0]
        text, confidence = line[1]
        print(f"{idx+1}. 文字: {text}  (置信度: {confidence:.4f})")
        print(f"   坐标: {box}\n")

if __name__ == "__main__":
    # 请将下面的路径替换为您自己图片的路径
    test_image = "test.png"   # 例如有一张桶的照片，桶上印字
    run_ocr(test_image)