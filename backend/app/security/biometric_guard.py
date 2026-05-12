class BiometricGuardService:
    def verify_face_and_voice(self, profile_id: str) -> tuple[bool, str]:
        # TODO: Integrate OpenCV + face_recognition + anti-spoofing voice pipeline.
        return False, f"Biometric verification not implemented yet for {profile_id}."
