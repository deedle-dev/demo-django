# demo-django

A small blog written with Django and Django REST framework.

It has security holes, bugs and slow code in it **on purpose**.
It is the code behind [Deedle's example Django report](https://deedle.dev/example/django).
[Deedle](https://deedle.dev) reviews code with fixed rules and no AI.

> [!WARNING]
> Don't deploy this, and don't copy code from it. It is insecure on
> purpose. The keys and passwords in it are made up.

## What it is for

- **Read a report beside its code.** Findings in [the example report](https://deedle.dev/example/django)
  link to their lines here.
- **Try a code scanner on it.** [PLANTED.md](PLANTED.md) lists the planted
  mistakes and where each one is, so you can see what a tool finds and
  what it misses.
- **Compare wrong with right.** Most mistakes sit beside the same job done
  properly.

## What the blog does

- Posts with tags, drafts, comments and attached files
- Accounts: sign up, a profile, a change of password, and invites
- Search, an archive and a page of statistics
- A shop of posts for sale, with purchases and receipts
- Feedback from readers: notes, bookmarks, ratings and polls
- A JSON API, feeds, and a studio for writers
- Tools for staff to take posts down

## Built with

- Python 3.12
- Django 6.1
- Django REST framework 3.18
- PostgreSQL, through psycopg 3

## Layout

| Where | What |
|---|---|
| `config/` | The settings and the root `urls.py` |
| `blog/` | The blog itself: models, views, forms, middleware and template tags |
| `api/` | The JSON API, with its serializers, and the feeds |
| `articles/` | An older app that splits its models, views and URLs into packages |
| `events/` | An app whose pages were never connected |
| `newsletter/` | An app that was never installed |
| `templates/` | The pages |

## Scan it yourself

1. Fork this repository, or download it.
2. Make a free account at [deedle.dev](https://deedle.dev).
3. Pick your fork, or choose **Scan a folder** and pick your copy.

## Running it

It is made to be read and scanned, not run, so there are no set-up steps.
Some of the planted mistakes may stop parts of it from working.

## The same blog in other frameworks

[Flask](https://github.com/deedle-dev/demo-flask), [FastAPI](https://github.com/deedle-dev/demo-fastapi), [Express](https://github.com/deedle-dev/demo-express) and [Next.js](https://github.com/deedle-dev/demo-nextjs)

## Licence

[MIT](LICENSE). Use the code as you like. It has mistakes in it on purpose,
so don't build on it.
