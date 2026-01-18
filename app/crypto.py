"""
AES-256-CBC Encryption/Decryption utilities for NIN API communication
"""
import base64
import json
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from typing import Dict, Any
from .config import settings


class CryptoService:
    """Handles encryption and decryption for NIN API communication"""
    
    def __init__(self):
        """Initialize with encryption key and IV from settings"""
        self.key = settings.encryption_key.encode('utf-8')
        self.iv = settings.encryption_iv.encode('utf-8')
        
        # Ensure key is 16 bytes for AES-256-CBC (pad if necessary)
        if len(self.key) < 16:
            self.key = self.key.ljust(16, b'\0')
        elif len(self.key) > 16:
            self.key = self.key[:16]
    
    def encrypt_payload(self, data: Dict[str, Any]) -> str:
        """
        Encrypt JSON data to Base64-encoded string
        
        Args:
            data: Dictionary to encrypt
            
        Returns:
            Base64-encoded encrypted string
        """
        try:
            # Convert dict to JSON string
            json_string = json.dumps(data)
            
            # Create AES cipher
            cipher = AES.new(self.key, AES.MODE_CBC, self.iv)
            
            # Pad and encrypt
            padded_data = pad(json_string.encode('utf-8'), AES.block_size)
            encrypted = cipher.encrypt(padded_data)
            
            # Base64 encode
            encoded = base64.b64encode(encrypted).decode('utf-8')
            
            return encoded
            
        except Exception as e:
            raise ValueError(f"Encryption failed: {str(e)}")
    
    def decrypt_payload(self, payload: str) -> Dict[str, Any]:
        """
        Decrypt Base64-encoded string to JSON data
        
        Args:
            payload: Base64-encoded encrypted string
            
        Returns:
            Decrypted dictionary
        """
        try:
            # Base64 decode
            encrypted = base64.b64decode(payload)
            
            # Create AES cipher
            cipher = AES.new(self.key, AES.MODE_CBC, self.iv)
            
            # Decrypt and unpad
            decrypted = cipher.decrypt(encrypted)
            unpadded = unpad(decrypted, AES.block_size)
            
            # Parse JSON
            json_string = unpadded.decode('utf-8')
            data = json.loads(json_string)
            
            return data
            
        except Exception as e:
            raise ValueError(f"Decryption failed: {str(e)}")


# Global crypto service instance
crypto_service = CryptoService()
