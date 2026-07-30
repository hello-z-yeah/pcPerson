#!/usr/bin/env python3
##!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#1118#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# =================================================#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


##!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ----#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread |#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex":#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir":#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=C#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0,#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = c#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        ##!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTk#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=C#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2,#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3,#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10,#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.C#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32,#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32,#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=B#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 py#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 pyserial"
        sim_color = "#F59E0B" if self.simulation_mode else "#10B981"
        self.sim_label =#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 pyserial"
        sim_color = "#F59E0B" if self.simulation_mode else "#10B981"
        self.sim_label = ctk.CTkLabel(
            card, text=f"● {sim_text}", text_color=sim_color,
            font=("Microsoft YaHei#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 pyserial"
        sim_color = "#F59E0B" if self.simulation_mode else "#10B981"
        self.sim_label = ctk.CTkLabel(
            card, text=f"● {sim_text}", text_color=sim_color,
            font=("Microsoft YaHei UI", 11))
        self.sim_label.grid(row=1, column=8, columnspan=3, padx=(20, 12),
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 pyserial"
        sim_color = "#F59E0B" if self.simulation_mode else "#10B981"
        self.sim_label = ctk.CTkLabel(
            card, text=f"● {sim_text}", text_color=sim_color,
            font=("Microsoft YaHei UI", 11))
        self.sim_label.grid(row=1, column=8, columnspan=3, padx=(20, 12),
                            pady=(0, 10), sticky="e")

    # --------------------------------------------------------
    # 中部主区：左 监控 + 右 指令库
    # --------------------------------------------------------
    def _build_main_content(self):
        container =#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 pyserial"
        sim_color = "#F59E0B" if self.simulation_mode else "#10B981"
        self.sim_label = ctk.CTkLabel(
            card, text=f"● {sim_text}", text_color=sim_color,
            font=("Microsoft YaHei UI", 11))
        self.sim_label.grid(row=1, column=8, columnspan=3, padx=(20, 12),
                            pady=(0, 10), sticky="e")

    # --------------------------------------------------------
    # 中部主区：左 监控 + 右 指令库
    # --------------------------------------------------------
    def _build_main_content(self):
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=1, column=0, sticky="nsew", padx#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 pyserial"
        sim_color = "#F59E0B" if self.simulation_mode else "#10B981"
        self.sim_label = ctk.CTkLabel(
            card, text=f"● {sim_text}", text_color=sim_color,
            font=("Microsoft YaHei UI", 11))
        self.sim_label.grid(row=1, column=8, columnspan=3, padx=(20, 12),
                            pady=(0, 10), sticky="e")

    # --------------------------------------------------------
    # 中部主区：左 监控 + 右 指令库
    # --------------------------------------------------------
    def _build_main_content(self):
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=1, column=0, sticky="nsew", padx=12, pady=6)
        container.grid_columnconfigure(0, weight=6)#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 pyserial"
        sim_color = "#F59E0B" if self.simulation_mode else "#10B981"
        self.sim_label = ctk.CTkLabel(
            card, text=f"● {sim_text}", text_color=sim_color,
            font=("Microsoft YaHei UI", 11))
        self.sim_label.grid(row=1, column=8, columnspan=3, padx=(20, 12),
                            pady=(0, 10), sticky="e")

    # --------------------------------------------------------
    # 中部主区：左 监控 + 右 指令库
    # --------------------------------------------------------
    def _build_main_content(self):
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=1, column=0, sticky="nsew", padx=12, pady=6)
        container.grid_columnconfigure(0, weight=6)   # 60%
        container.grid_columnconfigure(1, weight=4)   # 40%
        container.grid_rowconfigure(0, weight=1)

        self._build_monitor_card(container#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 pyserial"
        sim_color = "#F59E0B" if self.simulation_mode else "#10B981"
        self.sim_label = ctk.CTkLabel(
            card, text=f"● {sim_text}", text_color=sim_color,
            font=("Microsoft YaHei UI", 11))
        self.sim_label.grid(row=1, column=8, columnspan=3, padx=(20, 12),
                            pady=(0, 10), sticky="e")

    # --------------------------------------------------------
    # 中部主区：左 监控 + 右 指令库
    # --------------------------------------------------------
    def _build_main_content(self):
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=1, column=0, sticky="nsew", padx=12, pady=6)
        container.grid_columnconfigure(0, weight=6)   # 60%
        container.grid_columnconfigure(1, weight=4)   # 40%
        container.grid_rowconfigure(0, weight=1)

        self._build_monitor_card(container)
        self._build_command_lib_card(container)

    # ----- 左：实时监控 -----
    def#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 pyserial"
        sim_color = "#F59E0B" if self.simulation_mode else "#10B981"
        self.sim_label = ctk.CTkLabel(
            card, text=f"● {sim_text}", text_color=sim_color,
            font=("Microsoft YaHei UI", 11))
        self.sim_label.grid(row=1, column=8, columnspan=3, padx=(20, 12),
                            pady=(0, 10), sticky="e")

    # --------------------------------------------------------
    # 中部主区：左 监控 + 右 指令库
    # --------------------------------------------------------
    def _build_main_content(self):
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=1, column=0, sticky="nsew", padx=12, pady=6)
        container.grid_columnconfigure(0, weight=6)   # 60%
        container.grid_columnconfigure(1, weight=4)   # 40%
        container.grid_rowconfigure(0, weight=1)

        self._build_monitor_card(container)
        self._build_command_lib_card(container)

    # ----- 左：实时监控 -----
    def _build_monitor_card(self, master):
        card = self._card_frame(master)
        card.grid(row=0, column=0, sticky="#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 pyserial"
        sim_color = "#F59E0B" if self.simulation_mode else "#10B981"
        self.sim_label = ctk.CTkLabel(
            card, text=f"● {sim_text}", text_color=sim_color,
            font=("Microsoft YaHei UI", 11))
        self.sim_label.grid(row=1, column=8, columnspan=3, padx=(20, 12),
                            pady=(0, 10), sticky="e")

    # --------------------------------------------------------
    # 中部主区：左 监控 + 右 指令库
    # --------------------------------------------------------
    def _build_main_content(self):
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=1, column=0, sticky="nsew", padx=12, pady=6)
        container.grid_columnconfigure(0, weight=6)   # 60%
        container.grid_columnconfigure(1, weight=4)   # 40%
        container.grid_rowconfigure(0, weight=1)

        self._build_monitor_card(container)
        self._build_command_lib_card(container)

    # ----- 左：实时监控 -----
    def _build_monitor_card(self, master):
        card = self._card_frame(master)
        card.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        card.grid_columnconfigure(0, weight#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 pyserial"
        sim_color = "#F59E0B" if self.simulation_mode else "#10B981"
        self.sim_label = ctk.CTkLabel(
            card, text=f"● {sim_text}", text_color=sim_color,
            font=("Microsoft YaHei UI", 11))
        self.sim_label.grid(row=1, column=8, columnspan=3, padx=(20, 12),
                            pady=(0, 10), sticky="e")

    # --------------------------------------------------------
    # 中部主区：左 监控 + 右 指令库
    # --------------------------------------------------------
    def _build_main_content(self):
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=1, column=0, sticky="nsew", padx=12, pady=6)
        container.grid_columnconfigure(0, weight=6)   # 60%
        container.grid_columnconfigure(1, weight=4)   # 40%
        container.grid_rowconfigure(0, weight=1)

        self._build_monitor_card(container)
        self._build_command_lib_card(container)

    # ----- 左：实时监控 -----
    def _build_monitor_card(self, master):
        card = self._card_frame(master)
        card.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        card.grid_columnconfigure(0, weight=1)
        card.grid_rowconfigure(1, weight=1)

        # 标题行
        head = ctk.CTkFrame(card, fg_color="transparent")
        head.grid#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 pyserial"
        sim_color = "#F59E0B" if self.simulation_mode else "#10B981"
        self.sim_label = ctk.CTkLabel(
            card, text=f"● {sim_text}", text_color=sim_color,
            font=("Microsoft YaHei UI", 11))
        self.sim_label.grid(row=1, column=8, columnspan=3, padx=(20, 12),
                            pady=(0, 10), sticky="e")

    # --------------------------------------------------------
    # 中部主区：左 监控 + 右 指令库
    # --------------------------------------------------------
    def _build_main_content(self):
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=1, column=0, sticky="nsew", padx=12, pady=6)
        container.grid_columnconfigure(0, weight=6)   # 60%
        container.grid_columnconfigure(1, weight=4)   # 40%
        container.grid_rowconfigure(0, weight=1)

        self._build_monitor_card(container)
        self._build_command_lib_card(container)

    # ----- 左：实时监控 -----
    def _build_monitor_card(self, master):
        card = self._card_frame(master)
        card.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        card.grid_columnconfigure(0, weight=1)
        card.grid_rowconfigure(1, weight=1)

        # 标题行
        head = ctk.CTkFrame(card, fg_color="transparent")
        head.grid(row=0, column=0, sticky="ew", padx=12, pady=(10,#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 pyserial"
        sim_color = "#F59E0B" if self.simulation_mode else "#10B981"
        self.sim_label = ctk.CTkLabel(
            card, text=f"● {sim_text}", text_color=sim_color,
            font=("Microsoft YaHei UI", 11))
        self.sim_label.grid(row=1, column=8, columnspan=3, padx=(20, 12),
                            pady=(0, 10), sticky="e")

    # --------------------------------------------------------
    # 中部主区：左 监控 + 右 指令库
    # --------------------------------------------------------
    def _build_main_content(self):
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=1, column=0, sticky="nsew", padx=12, pady=6)
        container.grid_columnconfigure(0, weight=6)   # 60%
        container.grid_columnconfigure(1, weight=4)   # 40%
        container.grid_rowconfigure(0, weight=1)

        self._build_monitor_card(container)
        self._build_command_lib_card(container)

    # ----- 左：实时监控 -----
    def _build_monitor_card(self, master):
        card = self._card_frame(master)
        card.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        card.grid_columnconfigure(0, weight=1)
        card.grid_rowconfigure(1, weight=1)

        # 标题行
        head = ctk.CTkFrame(card, fg_color="transparent")
        head.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 4))
        head.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            head, text="📊 实#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 pyserial"
        sim_color = "#F59E0B" if self.simulation_mode else "#10B981"
        self.sim_label = ctk.CTkLabel(
            card, text=f"● {sim_text}", text_color=sim_color,
            font=("Microsoft YaHei UI", 11))
        self.sim_label.grid(row=1, column=8, columnspan=3, padx=(20, 12),
                            pady=(0, 10), sticky="e")

    # --------------------------------------------------------
    # 中部主区：左 监控 + 右 指令库
    # --------------------------------------------------------
    def _build_main_content(self):
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=1, column=0, sticky="nsew", padx=12, pady=6)
        container.grid_columnconfigure(0, weight=6)   # 60%
        container.grid_columnconfigure(1, weight=4)   # 40%
        container.grid_rowconfigure(0, weight=1)

        self._build_monitor_card(container)
        self._build_command_lib_card(container)

    # ----- 左：实时监控 -----
    def _build_monitor_card(self, master):
        card = self._card_frame(master)
        card.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        card.grid_columnconfigure(0, weight=1)
        card.grid_rowconfigure(1, weight=1)

        # 标题行
        head = ctk.CTkFrame(card, fg_color="transparent")
        head.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 4))
        head.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            head, text="📊 实时数据监控",
            font=("Microsoft YaHe#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 pyserial"
        sim_color = "#F59E0B" if self.simulation_mode else "#10B981"
        self.sim_label = ctk.CTkLabel(
            card, text=f"● {sim_text}", text_color=sim_color,
            font=("Microsoft YaHei UI", 11))
        self.sim_label.grid(row=1, column=8, columnspan=3, padx=(20, 12),
                            pady=(0, 10), sticky="e")

    # --------------------------------------------------------
    # 中部主区：左 监控 + 右 指令库
    # --------------------------------------------------------
    def _build_main_content(self):
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=1, column=0, sticky="nsew", padx=12, pady=6)
        container.grid_columnconfigure(0, weight=6)   # 60%
        container.grid_columnconfigure(1, weight=4)   # 40%
        container.grid_rowconfigure(0, weight=1)

        self._build_monitor_card(container)
        self._build_command_lib_card(container)

    # ----- 左：实时监控 -----
    def _build_monitor_card(self, master):
        card = self._card_frame(master)
        card.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        card.grid_columnconfigure(0, weight=1)
        card.grid_rowconfigure(1, weight=1)

        # 标题行
        head = ctk.CTkFrame(card, fg_color="transparent")
        head.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 4))
        head.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            head, text="📊 实时数据监控",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN).grid(row=0, column=0, sticky="w")

        right = ctk.CTkFrame(head, fg_color="transparent")
        right.grid(row=0, column=1, sticky="e")

        ctk.CTkLabel(right, text="格式:", text_color=TEXT_SUB,
                     font=("#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
串口协议解析工具 v1.2.0
- 单文件架构，基于 Python 3.10+ / CustomTkinter
- Dark Mode 科技风
- 支持真实 pyserial 串口收发 + 离线模拟模式
"""

from __future__ import annotations

import threading
import time
import random
from datetime import datetime

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

try:
    import serial  # type: ignore
    import serial.tools.list_ports  # type: ignore
    PYSERIAL_AVAILABLE = True
except ImportError:  # pragma: no cover
    PYSERIAL_AVAILABLE = False


# ============================================================
# 配色方案
# ============================================================
APP_BG = "#111827"
CARD_BG = "#1F2937"
BORDER = "#374151"
PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"
TEXT_MAIN = "#F9FAFB"
TEXT_SUB = "#9CA3AF"
HEADER_BG = "#111827"
ROW_SEL = "#2563EB"

APP_TITLE = "串口协议解析工具 v1.2.0"


# ============================================================
# 工具函数
# ============================================================
def now_ts(fmt: str = "%H:%M:%S.%f") -> str:
    return datetime.now().strftime(fmt)[:-3]


def hex_to_bytes(text: str) -> bytes:
    """将 'AA 01 02' 或 'AA0102' 形式字符串转为 bytes。"""
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    if len(cleaned) % 2 != 0:
        raise ValueError("HEX 字符串长度必须为偶数")
    return bytes.fromhex(cleaned)


def bytes_to_hex(data: bytes, sep: str = " ") -> str:
    return sep.join(f"{b:02X}" for b in data)


def safe_hex_to_str(text: str) -> str:
    """容错转换：失败时返回空串。"""
    try:
        return bytes_to_bytes_hex_str(text)
    except Exception:
        return ""


def bytes_to_bytes_hex_str(text: str) -> str:
    cleaned = text.replace(" ", "").replace("\t", "").replace("\n", "")
    return bytes_to_hex(bytes.fromhex(cleaned))


# ============================================================
# 主应用
# ============================================================
class SerialProtocolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---- 全局配置 ----
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1080, 720)
        self.configure(fg_color=APP_BG)

        # ---- 运行时状态 ----
        self.serial_port = None  # type: ignore[var-annotated]
        self.serial_connected = False
        self.simulation_mode = not PYSERIAL_AVAILABLE
        self.receive_thread: threading.Thread | None = None
        self.running = True
        self.rx_bytes = 0
        self.tx_bytes = 0
        self.err_count = 0

        # 定时发送
        self.timed_sending = False
        self.timed_thread: threading.Thread | None = None

        # 监控显示参数
        self.display_format = ctk.StringVar(value="HEX")
        self.show_timestamp = ctk.BooleanVar(value=True)

        # 指令库数据（内存中维护）
        self.command_lib: list[dict] = [
            {"id": 1, "name": "查询版本", "hex": "AA 01 00 FF"},
            {"id": 2, "name": "心跳包", "hex": "AA 02 00 FF"},
            {"id": 3, "name": "复位", "hex": "AA 03 00 55"},
        ]
        self._next_cmd_id = 4

        # 协议属性默认模板
        self.protocol_props: list[dict] = [
            {"name": "frame_head", "dir": "发送", "value": "0xAA", "desc": "帧头"},
            {"name": "cmd_type", "dir": "发送", "value": "0x01", "desc": "指令类型"},
            {"name": "length", "dir": "双向", "value": "0x04", "desc": "数据长度"},
            {"name": "payload", "dir": "发送", "value": "0x00", "desc": "有效载荷"},
            {"name": "checksum", "dir": "接收", "value": "0xFF", "desc": "校验和"},
        ]

        # ---- 构建 UI ----
        self._setup_ttk_style()
        self._build_layout()

        # ---- 启动后台任务 ----
        self.after(100, self._periodic_update_status)

    # --------------------------------------------------------
    # ttk 样式（Treeview 深色适配）
    # --------------------------------------------------------
    def _setup_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.Treeview",
            background=CARD_BG,
            foreground=TEXT_MAIN,
            fieldbackground=CARD_BG,
            bordercolor=BORDER,
            rowheight=28,
            font=("Consolas", 12),
        )
        style.configure(
            "Dark.Treeview.Heading",
            background=HEADER_BG,
            foreground=TEXT_MAIN,
            bordercolor=BORDER,
            font=("Microsoft YaHei UI", 11, "bold"),
            relief="flat",
        )
        style.map(
            "Dark.Treeview",
            background=[("selected", ROW_SEL)],
            foreground=[("selected", TEXT_MAIN)],
        )
        style.map(
            "Dark.Treeview.Heading",
            background=[("active", BORDER)],
        )

    # --------------------------------------------------------
    # 整体布局
    # --------------------------------------------------------
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=1)
        # 0=顶栏 1=中部主区 2=底部协议 3=状态栏
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=2)
        self.grid_rowconfigure(3, weight=0)

        self._build_top_bar()
        self._build_main_content()
        self._build_bottom_panel()
        self._build_status_bar()

    def _card_frame(self, master, **kwargs):
        """统一的卡片容器。"""
        defaults = dict(
            fg_color=CARD_BG,
            border_width=1,
            border_color=BORDER,
            corner_radius=8,
        )
        defaults.update(kwargs)
        return ctk.CTkFrame(master, **defaults)

    # --------------------------------------------------------
    # 顶部串口控制栏
    # --------------------------------------------------------
    def _build_top_bar(self):
        card = self._card_frame(self)
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=(12, 6))
        card.grid_columnconfigure(8, weight=1)  # 让中间有弹性

        title = ctk.CTkLabel(
            card,
            text="⚙  串口控制",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN,
        )
        title.grid(row=0, column=0, padx=(14, 18), pady=12, sticky="w")

        # 串口号
        ctk.CTkLabel(card, text="串口号", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=1, padx=(6, 4), pady=12, sticky="e")
        ports = self._list_serial_ports()
        self.port_var = ctk.StringVar(value=ports[0] if ports else "COM3")
        self.port_menu = ctk.CTkOptionMenu(
            card, values=ports or ["COM3"], variable=self.port_var,
            width=110, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN, dropdown_fg_color=CARD_BG,
            dropdown_text_color=TEXT_MAIN, dropdown_hover_color=PRIMARY)
        self.port_menu.grid(row=0, column=2, padx=4, pady=10, sticky="w")

        refresh_btn = ctk.CTkButton(
            card, text="⟳", width=34, fg_color=APP_BG, border_width=1,
            border_color=BORDER, hover_color=BORDER, text_color=TEXT_MAIN,
            command=self._refresh_ports)
        refresh_btn.grid(row=0, column=3, padx=2, pady=10, sticky="w")

        # 波特率
        ctk.CTkLabel(card, text="波特率", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=4, padx=(10, 4), pady=12, sticky="e")
        self.baud_var = ctk.StringVar(value="115200")
        baud_menu = ctk.CTkOptionMenu(
            card, values=["9600", "19200", "38400", "57600", "115200",
                          "230400", "460800", "921600"],
            variable=self.baud_var, width=110, fg_color=APP_BG,
            button_color=PRIMARY, button_hover_color=PRIMARY_HOVER,
            border_color=BORDER, text_color=TEXT_MAIN,
            dropdown_fg_color=CARD_BG, dropdown_text_color=TEXT_MAIN,
            dropdown_hover_color=PRIMARY)
        baud_menu.grid(row=0, column=5, padx=4, pady=10, sticky="w")

        # 数据位 / 停止位 / 校验位
        ctk.CTkLabel(card, text="数据位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=6, padx=(10, 4), pady=12, sticky="e")
        self.databits_var = ctk.StringVar(value="8")
        ctk.CTkOptionMenu(
            card, values=["5", "6", "7", "8"], variable=self.databits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=0, column=7, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="停止位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=1, padx=(6, 4), pady=12, sticky="e")
        self.stopbits_var = ctk.StringVar(value="1")
        ctk.CTkOptionMenu(
            card, values=["1", "1.5", "2"], variable=self.stopbits_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=2, padx=2, pady=10, sticky="w")

        ctk.CTkLabel(card, text="校验位", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=1, column=4, padx=(10, 4), pady=12, sticky="e")
        self.parity_var = ctk.StringVar(value="N")
        ctk.CTkOptionMenu(
            card, values=["N", "E", "O"], variable=self.parity_var,
            width=60, fg_color=APP_BG, button_color=PRIMARY,
            button_hover_color=PRIMARY_HOVER, border_color=BORDER,
            text_color=TEXT_MAIN).grid(row=1, column=5, padx=2, pady=10, sticky="w")

        # 打开/关闭串口 主按钮
        self.connect_btn = ctk.CTkButton(
            card, text="打开串口", width=120, height=36,
            fg_color=PRIMARY, hover_color=PRIMARY_HOVER, text_color=TEXT_MAIN,
            font=("Microsoft YaHei UI", 13, "bold"),
            command=self._toggle_serial)
        self.connect_btn.grid(row=0, column=8, padx=(20, 10), pady=10, sticky="e")

        # 右侧功能按钮
        clear_log_btn = ctk.CTkButton(
            card, text="清空日志", width=90, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._clear_monitor)
        clear_log_btn.grid(row=0, column=9, padx=4, pady=10, sticky="e")

        self.lib_visible = ctk.BooleanVar(value=True)
        lib_toggle_btn = ctk.CTkButton(
            card, text="隐藏指令库", width=110, height=32, fg_color=APP_BG,
            border_width=1, border_color=BORDER, hover_color=BORDER,
            text_color=TEXT_MAIN, command=self._toggle_command_lib)
        lib_toggle_btn.grid(row=0, column=10, padx=(4, 12), pady=10, sticky="e")

        # 第二行右侧模拟模式标识
        sim_text = "离线模拟模式（未检测到 pyserial）" if self.simulation_mode else "已加载 pyserial"
        sim_color = "#F59E0B" if self.simulation_mode else "#10B981"
        self.sim_label = ctk.CTkLabel(
            card, text=f"● {sim_text}", text_color=sim_color,
            font=("Microsoft YaHei UI", 11))
        self.sim_label.grid(row=1, column=8, columnspan=3, padx=(20, 12),
                            pady=(0, 10), sticky="e")

    # --------------------------------------------------------
    # 中部主区：左 监控 + 右 指令库
    # --------------------------------------------------------
    def _build_main_content(self):
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=1, column=0, sticky="nsew", padx=12, pady=6)
        container.grid_columnconfigure(0, weight=6)   # 60%
        container.grid_columnconfigure(1, weight=4)   # 40%
        container.grid_rowconfigure(0, weight=1)

        self._build_monitor_card(container)
        self._build_command_lib_card(container)

    # ----- 左：实时监控 -----
    def _build_monitor_card(self, master):
        card = self._card_frame(master)
        card.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        card.grid_columnconfigure(0, weight=1)
        card.grid_rowconfigure(1, weight=1)

        # 标题行
        head = ctk.CTkFrame(card, fg_color="transparent")
        head.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 4))
        head.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            head, text="📊 实时数据监控",
            font=("Microsoft YaHei UI", 14, "bold"),
            text_color=TEXT_MAIN).grid(row=0, column=0, sticky="w")

        right = ctk.CTkFrame(head, fg_color="transparent")
        right.grid(row=0, column=1, sticky="e")

        ctk.CTkLabel(right, text="格式:", text_color=TEXT_SUB,
                     font=("Microsoft YaHei UI", 12)).grid(
            row=0, column=0,