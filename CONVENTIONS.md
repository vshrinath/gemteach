# Coding Conventions — Founding Fuel

Project-specific coding standards. For behavioral rules (how AI assistants should think and act), see `CLAUDE.md`.

---

## Tech Stack

- **Backend:** Django 4.2 + Wagtail CMS + Django REST Framework
- **Frontend:** Next.js + TypeScript + Tailwind
- **Auth:** Supabase JWT validation
- **Search:** Meilisearch v1.4

---

## Code Style

### Frontend (Next.js)
```tsx
// Named exports, typed props
export const Button = ({ label, onClick }: ButtonProps) => {
  return <button onClick={onClick}>{label}</button>;
};
```
- Named exports over default exports
- Typed props on all components
- Tailwind utility classes only — no inline styles

### Backend (Django)
```python
# Function-based view, clear logic
def article_detail(request, slug):
    article = get_object_or_404(Article, slug=slug)
    return render(request, 'article.html', {'article': article})
```
- **Prefer function-based views** unless CBVs clearly simplify
- Use `select_related`/`prefetch_related` to avoid N+1 queries
- Django forms with `is_valid()` validation
- Render via templates (no HTMX patterns)

### Naming
- **Components:** PascalCase (`ArticleCard`, `UserProfile`)
- **Functions:** camelCase (JS) / snake_case (Python)
- **Files:** kebab-case (TS/JS), snake_case (Python)
- **Models/Fields:** snake_case (`created_at`, `author_name`)
- **Models:** Always define `__str__` method

---

## Project Structure

```
cms/                         # Legacy Django app
  ├── views.py              # Main views
  ├── views/
  │   └── performance.py    # Performance-related views
  ├── models.py             # Core models
  ├── serializers.py        # DRF serializers
  ├── forms.py              # Django forms
  ├── urls.py               # URL routing
  └── authentication.py     # Supabase JWT auth

cms_wagtail/                # Wagtail CMS (primary)
  ├── models.py             # Wagtail page models
  ├── views.py              # Wagtail views
  ├── templates/            # Wagtail-specific templates
  └── api/
      ├── views.py          # API views
      └── serializers.py    # API serializers

templates/                  # Global templates
  ├── __base.html          # Base template
  ├── _*.html              # Partials (underscore prefix)
  └── ...

static/                     # Static assets (repo root)
  ├── css/
  ├── js/
  ├── img/
  └── fonts/
```

### Static Files
- Source: `/static/` (configured via `STATICFILES_DIRS`)
- Collected: `/staticfiles/` (via `collectstatic`)

---

## Django Conventions

### Views
- Legacy views: `cms/views.py`, `cms/views/performance.py`
- Wagtail views: `cms_wagtail/views.py`, `cms_wagtail/api/views.py`

### Serializers (DRF)
- Legacy: `cms/serializers.py`
- Wagtail API: `cms_wagtail/api/serializers.py`

### URLs
- Main routing: `cms/urls.py`, `cms_wagtail/urls*.py`
- Use descriptive names (`api_*`, content slugs)
- Follow existing patterns — not rigidly namespaced

### QuerySet Optimization
- Use `select_related()` for ForeignKey/OneToOne
- Use `prefetch_related()` for ManyToMany/reverse ForeignKey
- Existing APIs use `select_related` for comments/content — follow pattern

---

## Templates

### Inheritance
```django
{# Base templates in templates/ #}
{% extends "__base.html" %}

{# Wagtail extends its own bases #}
{% extends "cms_wagtail/base.html" %}
```

### Structure
- **Base templates:** `templates/__base*.html`, `templates/_nodedetail.html`
- **Partials:** `templates/_*.html` (underscore prefix)
- **Wagtail components:** `cms_wagtail/templates/`

### Template Dirs
```python
TEMPLATES['DIRS'] = [BASE_DIR / "templates"]
TEMPLATES['APP_DIRS'] = True  # Picks up app templates
```

---

## Authentication (Supabase)

### JWT Integration
```python
# Location: cms/authentication.py
# Class: SupabaseJWTAuthentication

# Tokens accepted from:
# - Authorization: Bearer <token>
# - Supabase cookies
# - X-Supabase-Auth header
```

### User Model
- Using default `django.contrib.auth.models.User`
- No custom user model

### Permissions
- DRF permissions on API views
- Example: `IsAuthenticatedOrReadOnly`
- Supabase JWT maps to Django user via custom auth class

---

## Testing

### Framework
- **Primary:** Django `TestCase` (in `tests/`)
- **Pytest:** Only for specific features (e.g., `tests/test_llm_service.py`)
- **Default:** Use Django `TestCase`

### Test Data
- No factory library in use
- Build test data in `setUp()` via model constructors:
  ```python
  def setUp(self):
      self.article = Article.objects.create(
          title="Test",
          slug="test",
          author=self.user
      )
  ```

### Running Tests
```bash
python manage.py test                    # Django tests
pytest tests/test_llm_service.py         # Specific pytest tests
```

---

## Quick Reference

```bash
# Django
python manage.py runserver       # Dev server
python manage.py test            # Run tests
python manage.py makemigrations  # Create migrations
python manage.py migrate         # Apply migrations
python manage.py shell           # Django shell

# Frontend
npm run dev                      # Next.js dev
npm run lint                     # Lint
npm run test                     # Tests
```
