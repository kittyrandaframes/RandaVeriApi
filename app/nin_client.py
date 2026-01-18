"""
HTTP client for NIN Validation API communication
"""
import httpx
from typing import Dict, Any, Optional
from .config import settings
from .crypto import crypto_service


class NINAPIClient:
    """Client for communicating with the NIN Validation API"""
    
    def __init__(self):
        """Initialize with base URL from settings"""
        self.base_url = settings.nin_api_base_url
        self.timeout = 30.0
    
    async def send_encrypted_request(
        self,
        endpoint: str,
        data: Dict[str, Any],
        access_token: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Send encrypted request to NIN API and return decrypted response
        
        Args:
            endpoint: API endpoint (e.g., '/create_user', '/login')
            data: Data to encrypt and send
            access_token: Optional Bearer token for authenticated endpoints
            
        Returns:
            Decrypted response data
            
        Raises:
            httpx.HTTPError: If request fails
            ValueError: If encryption/decryption fails
        """
        try:
            # Encrypt the payload
            encrypted_payload = crypto_service.encrypt_payload(data)
            
            # Prepare request payload
            request_body = {"payload": encrypted_payload}
            
            # Prepare headers
            headers = {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Methods": "PUT, GET, POST"
            }
            
            # Add Bearer token if provided
            if access_token:
                headers["Authorization"] = f"Bearer {access_token}"
            
            # Construct full URL
            url = f"{self.base_url}{endpoint}"
            
            # Send request
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.post(
                    url,
                    json=request_body,
                    headers=headers
                )
                
                # Raise for HTTP errors
                response.raise_for_status()
                
                # Parse response
                response_json = response.json()
                
                # Decrypt the response payload
                if "payload" in response_json:
                    decrypted_data = crypto_service.decrypt_payload(response_json["payload"])
                    return decrypted_data
                else:
                    # Return as-is if no encrypted payload
                    return response_json
                    
        except httpx.HTTPError as e:
            raise Exception(f"NIN API request failed: {str(e)}")
        except ValueError as e:
            raise Exception(f"Encryption/decryption error: {str(e)}")
        except Exception as e:
            raise Exception(f"Unexpected error: {str(e)}")


# Global client instance
nin_api_client = NINAPIClient()
