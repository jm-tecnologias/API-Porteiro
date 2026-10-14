import qrcode as qr
from pathlib import Path


class QRCodeService:
    QRCODE_DIR = Path("media/qrcodes")

    @classmethod
    def generate_qrcode(cls, id_owner: str, model_token: str) -> tuple[str, str]:
        # id_owner
        # M - Member
        # V - Visitor
        # O - Ordinary visitor

        cls.QRCODE_DIR.mkdir(
            parents=True,
            exist_ok=True
        )
        code = f"{id_owner}{model_token}"

        image_qrcode = qr.make(code)
        image_qrcode.save(f"{cls.QRCODE_DIR}/{code}.png")

        return (
            code,
            f"media/qrcodes/{code}.png"
        )
