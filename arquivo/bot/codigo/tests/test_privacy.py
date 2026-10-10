from app.privacy import sanitize_for_ai


def test_sensitive_identifiers_are_removed():
    text = "Meu IP é 192.168.0.10, email iza@example.com e Steam 76561191234567890"
    sanitized = sanitize_for_ai(text)
    assert "192.168.0.10" not in sanitized
    assert "iza@example.com" not in sanitized
    assert "76561191234567890" not in sanitized
    assert "[IP REMOVIDO]" in sanitized
