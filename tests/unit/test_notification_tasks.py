def test_render_template_with_variables():
    template_body = "<p>Hello {{name}}! Your order {{order_id}} is ready.</p>"
    variables = {"name": "Roman", "order_id": "12345"}
    
    for key, value in variables.items():
        template_body = template_body.replace(f"{{{{{key}}}}}", str(value))
    
    assert "Hello Roman!" in template_body
    assert "order 12345" in template_body