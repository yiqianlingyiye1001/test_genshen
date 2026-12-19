import os
import subprocess

import pytest

ALLURE_BIN = r"D:\Tools\allure-2.46.2\bin\allure.bat"

if __name__ == "__main__":
    pytest.main([
        "-v", "-s",
    ])
    subprocess.run(
            [ALLURE_BIN, "generate", "-c", "-o", "report", "temps"],
            check=True,                        # 失败时抛 CalledProcessError
        )