def test_search_sql_injection(client):
    client.post("/tasks", json={"title": "Tâche confidentielle"})
    client.post("/tasks", json={"title": "Autre tâche"})

    response = client.get("/tasks/search?q=' OR '1'='1")

    assert response.status_code == 200
    assert response.get_json() == []

def test_import_yaml_rejects_dangerous_content(client):
    malicious_yaml = '!!python/object/apply:os.system ["echo hacked"]'

    response = client.post(
        "/tasks/import",
        data=malicious_yaml,
        content_type="text/plain"
    )

    assert response.status_code == 400

def test_wsgi_does_not_enable_debug_or_listen_on_all_interfaces():
    from pathlib import Path

    wsgi_file = Path(__file__).resolve().parents[1] / "wsgi.py"
    source = wsgi_file.read_text(encoding="utf-8")

    assert "debug=True" not in source
    assert 'host="0.0.0.0"' not in source
    assert "host='0.0.0.0'" not in source

