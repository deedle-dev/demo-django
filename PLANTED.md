# What is planted in demo-django

The mistakes put in this repository on purpose, each with the file it is
in and the code of the [Deedle rule](https://deedle.dev/rules) that finds
it. Most sit beside the same job done properly, which no rule should
report.
A row with the code `none` looks like a mistake and isn't one.

## The blog, and what only Django has

The blog is the `blog` app, with its API in `api`. Three more apps are
there for mistakes only a Django project can make.

- `newsletter` is never put in `INSTALLED_APPS`, so its models and
  templates are never loaded (STR001).
- `events` was added later. Its `migrations` folder has no `__init__.py`,
  so Django never runs its migration (MOD022), and its `urls.py` is never
  included, so none of its pages can be reached (STR011).
- `articles` is an older app that splits `models/`, `views/` and
  `urls/` into packages, one file each. Its `Post` has two links to
  `Author` with no `related_name` (MOD007). There are then two models
  named `Post`, and a check has to know which one a file means.

The template loads a tag library that does not exist (STR024), which
Flask has no equivalent of.

## The models

Every mistake below is in `blog/models.py`, on the blog's own fields.

| Field | Mistake | Code |
|---|---|---|
| `Post.author` | A `ForeignKey` with no `on_delete` | MOD010 |
| `Post.title`, `Post.body` | `null=True` on a text field | MOD002 |
| `Post.price` | Money in a `FloatField` | MOD003 |
| `Post.links` | A list as the default, shared by every post | MOD005 |
| `Post.created` | `datetime.now()` called once, when the file loads | MOD006 |
| `Post.updated` | Both `auto_now` and `auto_now_add` | MOD004 |
| `Comment.author` | `SET_NULL` on a field that can't be null | MOD011 |
| `Post.created` | `datetime.now()` has no time zone, and the settings turn time zones on | QRY026 |

`Attachment.file` has no validators of its own, but the form that takes it,
`AttachmentForm`, checks its size and its kind, so it is not a mistake.

`Post` has no `__str__` and `Tag` does (MOD001). `blog` has an empty
`migrations` folder and `articles` has none (MOD021, MOD020). `articles` keeps
its models in a `models/` package whose `__init__.py` is empty. A view imports
`Post`, which imports `Author`, so Django finds both, but nothing imports
`series.py`, so Django never finds `Series` (MOD024).

## The views

| File | Mistake | Code |
|---|---|---|
| `blog/views.py` | `post_list` reads each post's author and tags and counts its comments, one query each | QRY001, QRY003 |
| `blog/views.py` | `recent_comments` reads each comment's author and post | QRY001 |
| `blog/views.py` | `post_detail` counts the posts for each tag, one query each, in a loop that only appends | QRY002, HYG004 |
| `blog/views.py` | `post_delete` is open to anyone, turns CSRF off, deletes on a GET and reads any user's post. The five fixes meet, so the report shows them as one change. | SEC031, SEC030, SEC078, SEC035, QRY016 |
| `blog/views.py` | `search` builds SQL from the query string | SEC026 |
| `blog/views.py` | `calculate` runs what it is sent | SEC020, SEC021, SEC025 |
| `blog/views.py` | `stats` counts with `len()`, swallows every error and prints | QRY012, HYG001, HYG003 |
| `blog/views.py` | A Stripe secret written in the code, outside the settings | SEC004 |
| `config/settings.py` | `DEBUG`, the secret key and the hosts, with keys and the database password written in | SEC001, SEC002, SEC003, SEC004 |
| `config/settings.py` | CORS open to every website, and the CSRF middleware left out | SEC010, SEC006 |
| `config/settings.py` | No password rules, forms trusted from every .com site, and three safety headers turned off | SEC043, SEC045, SEC047, SEC048, SEC049 |
| `config/settings.py` | The debug toolbar is shown to every visitor, whatever `DEBUG` is | SEC105 |
| `config/settings.py` | `SESSION_COOKIE_HTTPONLY` is turned off, so any script on a page can read the login cookie | SEC094 |
| `blog/accounts.py` | `signup` keeps the password as typed | SEC037 |
| `blog/accounts.py` | `change_password` sets `.password` as typed | SEC038 |
| `blog/accounts.py` | `invite_link` builds a link from whatever host the request names | SEC044 |
| `blog/accounts.py` | `confirm_email` reads a signed link with no age limit, so it never runs out | SEC102 |
| `blog/accounts.py` | `profile` reads the user's email with no login check | SEC051 |
| `blog/accounts.py` | `close_account` deletes whichever account the address names, with no login. Only an admin should close another user's account, so it is High. The fix puts on it the app's own `@staff_member_required`, which `remove_account` has, as a login alone would let any user do it | SEC031 |
| `blog/editing.py` | `PostEdit` lets anyone change any post. Its generic view saves the post, so the open write is read from Django's code | SEC031 |
| `blog/editing.py` | `archive` pages through posts in no set order | QRY028 |
| `blog/editing.py` | `publish` makes two writes with no transaction | QRY029 |
| `blog/editing.py` | `about` can be shown inside any other site's page | SEC046 |
| `blog/editing.py` | `post_print` takes `post_id` where the address gives `pk` | STR013 |
| `blog/embeds.py` | `embed` drops the site's Content-Security-Policy for its page | SEC050 |
| `blog/signatures.py` | `signature_preview` marks the visitor's text safe after `clean`, which only tidies its spaces | SEC025 |
| the inbox page | The body of each note is written out with `\|safe`. `contact`, open to anyone, keeps it as it came, so a script in it runs for the editor who reads it. The notice above it is written out so too, and is no mistake, as only `answer_all` writes it, with text of its own | SEC039 |
| `blog/bios.py` | `bio_preview` marks safe what `bleach.clean` gave. The scan has none of bleach's code, so whether that is safe is not known, and the finding is a guess that says so | SEC025 |
| `blog/moderation.py` | `take_down` deletes a post behind `user_passes_test(lambda user: True)`, a test every visitor passes | SEC031 |
| `blog/moderation.py` | `take_down_all` deletes every post. `transaction.non_atomic_requests` only marks the view, and no login is asked | SEC031 |
| `blog/gates.py` | `confirm_copy` refuses a visitor only where the `token` sent differs from the session's. A visitor with no login sends both, so anyone can make the write | SEC031 |
| `blog/gates.py` | `touch_post` asks for a login only for posts titled `members`. The visitor picks the post, so anyone can make the write | SEC031 |
| `blog/gates.py` | `clear_posts` deletes every draft. Its helper `_published` only filters a query, and no login is asked | SEC031 |
| `blog/gates.py` | `empty_bin` deletes every draft. `transaction.atomic(using=...)` only wraps the view in a transaction, and no login is asked | SEC031 |
| `blog/gates.py` | `payment_hook` is called a hook, but checks nothing of who sent it, so anyone can make the write | SEC031 |
| `blog/gates.py` | `redeem` deletes posts by the `code` sent. The code is only looked up, so it is no OAuth callback, and anyone can make the write | SEC031 |
| `blog/gates.py` | `feature_post` sends a reader with no login on to the same page at the author's own address, built from the row and the path. That page runs the view too, so anyone can make the write | SEC031 |
| `blog/views.py` | `recent_comments` sends the newest comments to anyone. The API's `CommentList` asks for a login to list comments | Listed: sends private records (SEC032) |
| `blog/purchases.py` | `purchase` sends any reader's purchase to anyone, by its number, which counts up. Only `my_purchases`, behind a login, sends purchases otherwise, and only the reader's own | Listed: sends private records (SEC032), SEC035 |
| `blog/words.py` | `word_count` reads the body as JSON, and nothing catches bad JSON, so an empty body is answered with a 500 | HYG015 |
| `blog/searches.py` | `find_titles` puts the visitor's words in a cache key, which Django's memcached cache refuses when they hold a space | STR101 |
| `blog/admin.py` | `PostAdmin` lists `publisehd`, which `Post` has not got, so Django's checks stop `runserver` and `migrate` | STR099 |
| `config/settings.py` | `STATIC_ROOT` is a folder `STATICFILES_DIRS` lists too, so Django's checks stop `collectstatic` and `runserver` | STR100 |

Each view in `accounts.py` and `editing.py` has the same job done
properly beside it, lower in the same file.

`show_signature` has Django escape the text first, and
`show_bio` the bio. `RemovePost`, in
`blog/moderation.py`, asks for `blog.delete_post` with
`PermissionRequiredMixin`. In Django 6.1.3 that asks each auth backend,
and Django's own `ModelBackend` says no to a visitor who is not signed
in, so the view is behind a login. `take_down_mine` asks for a
login with `login_required` and deletes only the user's own posts.
`rename_post`, in `blog/gates.py`, refuses with a 404 every visitor
who is not signed in and the post's author, so it is behind a login.
`join`, beside it, makes a user and nothing else: a sign-up, open to
anyone on purpose. `sign_in` signs the caller in through its own helper
`_check_password`, so it is open to anyone on purpose too.
`purge_drafts` answers a visitor with the project's own
`HttpResponseUnauthorized`, whose `__init__` sets its status to 401,
before the write, so it is behind a login. `publish_all` is behind
`in_any_group`, whose test gathers the group names in a loop and then
asks for a login, so it is behind a login too.
`StudioMiddleware`, in `blog/studio.py`, sends a visitor with no login
to sign in on the routes under the `studio` namespace whose URL name it
does not list. So `studio_reset` is behind a login, and
`studio_sign_in`, whose name it lists, is open to anyone on purpose.
The routes of every other namespace go through untouched.
`members_purge`, in `blog/members.py`, is behind `members_only`, which
sends a visitor with no login to the sign-in page. The page they asked
for is only in the query of that address, after its `?`. So it is
behind a login. `CommentPurge`, in `api/views.py`, is behind
`StaffOrAuthor`, which refuses a visitor with no login in its `try` and
again in its `except`. So it is behind a login too.
`upload_avatar`, in `blog/avatars.py`, saves an upload under the name
it was sent with, and that is right in Django: it keeps only the last
part of the name and refuses `..`, so it is not a mistake.

`count_words`, in `blog/words.py`, answers bad JSON with a 400,
and so does `like_api` in `blog/feedback.py`.
`search_titles`, in `blog/searches.py`, hashes the words into its
key. `CommentAdmin`, in `blog/admin.py`, lists only names `Comment` has.

## Mistakes any Python project can make

`blog/helpers.py` holds one of each, listed in the table
below. `blog/guests.py` reads the CSV file
`blog/data/guest_authors.csv`, and `blog/printing.py` puts posts
on paper. `blog/legacy.py` was written for Python 2 and can't be
read at all.

| Function or name | Mistake | Code |
|---|---|---|
| `CACHE_URL` | A connection string with its password in it | SEC077 |
| `EMAILS_ENABLED` | On for any value the environment gives it, "false" too | SEC073 |
| `remember_login` | Writes a token into the log | SEC012 |
| `load_saved_search`, `load_theme` | Unpickles, and loads YAML with the full loader | SEC023, SEC024 |
| `password_digest` | Hashes a password with MD5 | SEC070 |
| `reset_token` | Makes a token with `random` | SEC071 |
| `password_matches` | Compares passwords as plain text | SEC074 |
| `notify_followers` | Sleeps and makes a request inside an async function | QRY042 |
| `require_staff` | Checks with `assert`, which `python -O` drops | SEC027 |
| `tidy_title` | `except Exception: pass` | HYG002 |
| `tag_line` | Builds a string with `+=` in a loop | HYG005 |
| `title_text` | `str()` round an f-string | HYG006 |
| `add_tag` | A list as a default argument, changed by the function | HYG007 |
| `is_draft`, `is_published` | `is "draft"`, and `== True` | HYG008, HYG009 |
| `log_titles` | `range(len(...))` to index a list | HYG010 |
| `tag_names` | `.keys()` to go over a dict | HYG011 |
| `has_late_comment` | Builds a list of every late comment only to see whether there is one | QRY101 |
| `first_published` | Sorts every date only to take the earliest | QRY103 |
| `linked_posts` | Takes each post from the front of a list, which moves all the rest | QRY104 |
| `as_text`, `warn_slow` | `force_text`, gone in Django 4.0, still brought in inside `as_text`, and the deprecated `logger.warn` | UPG001, UPG002 |
| `summary_for`, `reply_preview` | A copy of `summary_of`, and `comment_preview` with other names and numbers | HYG013, HYG014 |
| `send_digest`, `send_alert` | Logs in to the mail server before TLS is on, and uses TLS that checks no certificate | SEC107, SEC106 |
| `same_settings` | Compares two values as JSON text, where the same keys in another order differ | QRY120 |
| `load_prices` | Splits each line of a CSV file on commas | QRY138 |
| `fetch_feed` | Tries the feed again at once, with no wait between tries | QRY147 |
| `send_all` | Sends in batches of ten, each waiting for its slowest | QRY150 |
| `ping_all` | Starts a task for each follower and keeps none, so a task can be lost before it ends | QRY107 |
| `mail_all` | Builds a list of what each send gave back, only to throw it away | QRY110 |
| `ranked_pages` | Sorts the same posts again for every page | QRY139 |
| `resize_all` | Starts a new pool of workers for every album | QRY106 |
| `guest_authors`, in `blog/guests.py` | Reads `emial`, a column the CSV file's first line doesn't name | QRY323 |
| `PAGE_PRICE`, in `blog/printing.py` | A `Decimal` made from the float `0.15`, which is a little less (`POSTAGE` is made from text) | QRY327 |
| `Page.lines`, in `blog/printing.py` | A cache with no limit on a method keeps every page `booklet` makes (`Page.words` is kept on the page) | QRY145 |
| `write_page`, in `blog/printing.py` | Picks a temporary name before it makes the file, so someone else can take the name (`write_cover` makes the file at once) | SEC118 |
| `post_as_pdf`, in `blog/printing.py` | Reads the PDF whether or not pandoc made it (`post_as_epub` checks) | QRY326 |
| `hours_to_order`, in `blog/printing.py` | Takes a time with no zone from one with a zone, which raises `TypeError` (`days_to_order` gives both one) | QRY325 |
| `blog/legacy.py` | Python 2's `print` statement | PARSE001 |

## Work done again on every request

`blog/downloads.py` holds views that do more for each request than
their answer needs.

| View | Mistake | Code |
|---|---|---|
| `download` | Reads all of the file into memory to send it | QRY154 |
| `mirror` | Starts curl on every request, for a fetch Python can make itself | QRY146 |
| `visit` | Keeps each page a visitor opens in `OPENED`, and never lets any go | QRY145 |
| `weather` | Makes a new `requests.Session()`, with connections of its own, for every request | QRY111 |

## The API

The `api` app uses Django REST framework, so a report on this project
names it under "Packages checked".

| File | Mistake | Code |
|---|---|---|
| `api/serializers.py` | `PostSerializer` gives out every field | SEC013 |
| `api/serializers.py` | `SignupSerializer` sends the password back out | SEC015 |
| `api/views.py` | `PostList` says nothing about who may call it | SEC014 |
| `api/views.py` | `CommentUpdate` lets anyone change any comment | SEC033 |
| `api/views.py` | `Signup` never looks at whether the input was valid | QRY030 |
| `api/views.py` | `Signup` tells the caller what went wrong inside | SEC016 |
| `api/serializers.py` | `PostSummarySerializer`'s `summary` reads `get_summary`, and the method is named `get_sumary` | STR079 |
| `api/views.py` | `SearchReindex` signs no one in, so `IsAuthenticated` turns every caller away | STR098 |
| `api/feeds.py` | `Feed` lists posts, and `FeedPostSerializer` reads each post's author with a query of its own | QRY001 |
| `api/feeds.py` | `Feed` lists posts, and `FeedPostSerializer` asks for each post's tags with a query of its own | QRY003 |
| `api/feeds.py` | `Feed` lists posts, and `FeedPostSerializer` counts each post's comments with a query of its own | QRY002 |

`CommentSerializer`, `PasswordChangeSerializer`,
`PostPreviewSerializer`, `LatestFeed` and `CommentList` are
the same jobs done properly.

## Values followed through the project

These are only a problem when the value is a visitor's, and where it
came from is not on the line the mistake is on. The scan follows each
one back to the request, and the report says the route it took.

| File | Mistake | Code |
|---|---|---|
| `blog/attachments.py` | `open_attachment` opens the path it is handed. `attachment` hands it a part of the address | SEC079 |
| `blog/attachments.py` | `find_posts` puts a query together under a name, from the query string, and runs it two lines down | SEC026 |
| `blog/attachments.py` | `greeting` makes the visitor's text part of a template | SEC081 |
| `blog/attachments.py` | `check_name` checks the visitor's name with a pattern that can take seconds on a crafted one | SEC113 |
| `blog/attachments.py` | `named_file` opens a part of the address. Its converter (`blog/converters.py`) only cuts it short | SEC079 |

`open_attachment_file`, `post_search`, `hello` and
`validate_name` are the same jobs done properly. So is `saved_file`,
whose converter hands it an attachment the database found.

## Work the database could do

`blog/listings.py` leaves work to Python, or to a template, that the
query could do. `my_drafts`, `count_summary` and `latest_with_authors` do the same jobs properly.

| File | Mistake | Code |
|---|---|---|
| `blog/listings.py` | `drafts` joins two `Q` objects with `and`, so every user's drafts are listed | QRY062 |
| `blog/listings.py` | `post_stats` fetches every post to filter, count, add up or look for some of them, four queries where one would do | QRY063, QRY064 |
| `blog/listings.py` | `counts` counts posts three times, each a query of its own | QRY064 |
| `blog/listings.py` | `has_written` asks two `.exists()` queries joined with `or` | QRY064 |
| `blog/publishing.py` | `has_drafts` counts every draft only to see whether there is one | QRY066 |
| `blog/models.py` | `Post.views` has no index, and `popular_posts` in `publishing.py` filters by it alone | MOD015 |
| `blog/reports.py` | `authors_by_email` wraps `email` in `LOWER()`, so PostgreSQL can't use its index | QRY070 |
| `blog/reports.py` | `posts_with_no_title` compares with `= NULL`, which is never true | QRY069 |
| `blog/reports.py` | `titles_of` runs a query for each post (`titles_at_once` asks once) | QRY002 |
| `blog/reports.py` | `search`'s pattern starts with `%`, so no index can be used | QRY072 |
| `blog/reports.py` | `featured_post` sorts every post in a random order to keep one | QRY071 |
| `blog/reports.py` | `forget_views_of` is meant for one post, but with no `WHERE` it changes them all | QRY068 |
| `blog/editors.py` | `tags_with_no_post` asks for tags `NOT IN` the posts' titles, and `title` can be NULL, so it finds none once a post has no title | QRY073 |
| `blog/publishing.py` | `publish_drafts` calls a partner's site inside `transaction.atomic()` (`release_drafts` waits for `on_commit`) | QRY067 |
| `latest.html` | Reads each post's author and tags from what `latest` hands it, one query each | QRY001, QRY003 |
| `storefront.html` | Shows each post's `buyer_count`, a property in `blog/models.py` that asks the database, so the page runs one query for each post. The view has a join already and looks right by itself (`shop_window` brings the purchases with it) | QRY003 |
| `for_sale.html` | Keeps some of the posts `for_sale` hands it with `{% if %}` | QRY063 |

## Writes that go wrong

`blog/counters.py` saves rows in ways that go wrong as they run. The
app's `ready()`, in `blog/apps.py`, imports it as the site starts, so
its receivers are connected.

| File | Mistake | Code |
|---|---|---|
| `blog/counters.py` | `tidy_title` gets `pre_save` and saves the post again, which sends `pre_save` again, until Python gives up | QRY312 |
| `blog/counters.py` | `tag_all` catches `IntegrityError` inside `transaction.atomic()` and goes on, so the next query in the block fails | QRY314 |
| `blog/counters.py` | `copy_tags` saves a list of one tag on every pass of its loop | QRY002 |

`count_view` reads `post.views` after it saves an `F()` there. Django
6.1 reads the new value back as it saves, so that is right.
`publish_new` saves the post it gets `post_save` for only when the post
is new, so it runs once. `tag_each` puts each write in an `atomic()` of
its own, so a tag that is there already rolls back only that write.

## Lookups, forms and wiring that go wrong

`blog/reading.py`, `blog/signals.py`, `blog/management/clear_drafts.py`
and `new_draft` in `blog/writing.py` go wrong in how posts are found and
saved, and in code Django never runs.

| File | Mistake | Code |
|---|---|---|
| `blog/reading.py` | `buy` finds or makes a purchase by buyer and post, which nothing keeps unique, so two clicks at once make two | MOD031 |
| `blog/reading.py` | `tagged` asks `select_related()` for the tags, a relation to many rows, so the page fails | QRY175 |
| `blog/reading.py` | `find_by_fields` hands every key of the query string to `filter()` as its lookups | SEC097 |
| `blog/profiles.py` | `update_profile` sets every field the JSON body names on the account, through a copy, and `enumerate_records` and `set_obj_attr` in `blog/records.py`, so a reader can send `is_superuser` | SEC091 |
| `blog/writing.py` | `new_draft` saves the form with `commit=False` and never calls `save_m2m()`, so the tags chosen are lost | QRY171 |
| `blog/signals.py` | `note_published` is in a module nothing imports, so it never runs | MOD033 |
| `blog/management/clear_drafts.py` | The command is not in `management/commands/`, so `manage.py` never finds it | STR080 |

`filter_posts` keeps the keys to the fields a reader may find
posts by. `new_post` calls `save_m2m()` after it saves the post.
`storefront` joins the author, a foreign key, with `select_related()`.
`save_profile`, in `blog/profiles.py`, sets only the two names in
`EDITABLE`.

## Templates and scripts

The same set of mistakes is in `demo-flask`, so the template checks
can be seen side by side.

| File | Mistake | Code |
|---|---|---|
| `base.html` | A stylesheet that is not in the project | STR025 |
| `base.html` | A script loaded over plain http | SEC056 |
| `base.html` | A script from another site with no integrity check | SEC057 |
| the edit page | Extends a template that does not exist | STR023 |
| the edit page | Links to a URL name that does not exist | STR022 |
| the edit page | A link whose whole address is a value someone typed in | SEC058 |
| the edit page | A POST form with no CSRF token | SEC036 |
| the edit page | An attribute holding a variable with no quotes | SEC054 |
| the edit page | A variable inside an inline `onclick` | SEC053 |
| the edit page | A variable output through `\|safe` | SEC039 |
| the edit page | A block with escaping turned off | SEC040 |
| the edit page | Variables written straight into a script | SEC052 |
| the edit page | A template value passed to `innerHTML` | SEC059 |
| the login page | A password form sent with GET | SEC055 |
| `blog/old_tags.html` | Loads `staticfiles`, which Django 6.1.3, the version the demo runs, no longer has | STR024 |
| `blog/pages.html` | Loads `flatpages`, whose app `INSTALLED_APPS` does not list, so Django refuses the page | STR024 |
| `blog/titles.html` | Links to `post-edit` with no values, and its route needs the post's `pk` | STR022 |

`blog/numbers.html` loads `humanize`, whose app the settings add to
`INSTALLED_APPS`, so it is not a mistake.

## What the pages send

The pages in `templates/blog/feedback/` send to the views in
`blog/feedback.py`, and each mistake is in how the two fit together.
The right way is beside each one. The same mistakes are in
`demo-flask` and `demo-fastapi`.

| File | Mistake | Code |
|---|---|---|
| `blog/static/blog/feedback.js` | A like is sent to `/blog/feedback/likes/`, and the route is `/blog/feedback/like/` | STR060 |
| `report.html` | The last form leaves the slash off its address, and Django's redirect to it loses what was sent | STR060 |
| `login.html` | The form is sent to `/login/`, and no route answers it | STR060 |
| `rate.html` | The first form posts to `ratings`, which takes only GET | STR061 |
| `like.html` | The like button sends JSON to `like`, which reads a form | STR062 |
| `like.html` | The vote is sent with no CSRF token to `vote`, which wants one | STR063 |
| `report.html` | The first form sends a file without `enctype="multipart/form-data"` | STR064 |
| `form.html` | The form sends `mesage`, and `feedback` reads `message` | STR065 |
| `blog/static/blog/feedback.js` | `sendReport` gives fetch `data`, jQuery's name for the body, so nothing is sent | STR066 |
| `blog/static/blog/feedback.js` | `sendScreenshot` writes the multipart Content-Type by hand, with no boundary | STR067 |
| `blog/static/blog/feedback.js` | `sendRating` builds its address on `FEEDBACK` and ends at `/rates/`, a letter off `/rate/` | STR060 |
| `blog/static/blog/feedback.js` | `sendLikeAgain` sends through the page's own `postForm` to `/blog/feedback/likes/`, a letter off `/blog/feedback/like/` | STR060 |
| `poll.html` | The first button posts with HTMX and no token, to `vote`, which wants one | STR063 |
| `poll.html` | The first fetch sends its token in `X-CSRF-Token`, which Django doesn't read | STR063 |
| `preferences.html` | `preferences` reads the `newsletter` checkbox with `[ ]`, which fails when it is left unticked | STR068 |
| `preferences.html` | `preferences` reads `topics`, a box for each topic, with `.get()`, which keeps only the last | STR068 |
| `bookmarks.html` | `data-list-url` holds `/blog/feedback/svaed/`, and the route is `/blog/feedback/saved/` | STR060 |
| `bookmarks.html` | The script sends a DELETE to the address the button's `data-url` holds, and `bookmark` takes only POST | STR061 |
| `bookmarks.html` | The Remove button's `onclick` calls the page's `unsave` with `/blog/feedback/1/bookmrak/`, and the route is `/blog/feedback/1/bookmark/` | STR060 |
| `notes.html` | HTMX changes a note with a PUT, and `edit_note` reads `request.POST`, which Django fills only for a POST | STR069 |
| `notes.html` | HTMX adds a note, and `add_note` answers with a redirect, which HTMX puts inside the form | STR070 |
| `notes.html` | The first button puts `latest_notes`'s whole page, drawn in the site's layout, inside the list | STR071 |
| `notes.html` | The first script reads `note_count`'s answer as JSON, and it answers with a page | STR072 |
| `notes.html` | The last script reads `cuont` of `note_count_json`'s answer, which has only `count` | STR074 |

## The forms

`blog/forms.py` holds the blog's forms, and `blog/writing.py` the pages
that use them. Each form checks what it is sent with real rules: titles
that read as spam, a title the writer already has, links in a comment,
a file's size and kind. `PostForm` is written properly throughout. The
forms after it get how a form is set up wrong, in `__init__`, or the
order its checks run in. The API's `EventSerializer` is beside them, in
`api/serializers.py`.

| File | Mistake | Code |
|---|---|---|
| `blog/forms.py` | `CommentForm.clean_txt` never runs, as the form has no field named `txt`, so the check for links never happens | QRY074 |
| `api/serializers.py` | `EventSerializer.validate_titel` never runs, as the serializer has `title`, not `titel` | QRY074 |
| `blog/forms.py` | `SignupForm.clean_email` gives nothing back, so every account is made with no email | QRY075 |
| `api/serializers.py` | `EventSerializer.validate` gives nothing back, so `save()` is handed None | QRY075 |
| `blog/forms.py` | `TagForm.clean` never calls `super().clean()`, so a taken name fails at the database | QRY076 |
| `blog/writing.py` | `attach` gives `AttachmentForm` request.POST and not request.FILES | QRY079 |
| `blog/forms.py` | `ReportForm` takes `reporter` out of kwargs after `super().__init__()`, which refuses it | QRY080 |
| `blog/forms.py` | `PostFilterForm` narrows the tags in `self.fields` before `super().__init__()` has made them | QRY081 |
| `blog/forms.py` | `InviteForm.__init__` never calls `super().__init__()`, so the form has no fields | QRY082 |
| `blog/forms.py` | `EventForm.clean_starts` reads `ends`, which is cleaned after `starts` | QRY083 |
| `blog/forms.py` | `NewPasswordForm.clean` reads both passwords with `[ ]`, which fails when one is left empty | QRY084 |
| `blog/forms.py` | `RenameForm` gives `UnicodeUsernameValidator` as it is, so any name is let through | QRY085 |
| `join.html` | The page draws `form.emial`, which `JoinForm` hasn't got, so the field never shows | STR073 |
| `blog/writing.py` | `join` reads `cleaned_data["usrname"]`, which the form hasn't got, so a sent form fails | STR073 |

## Open on purpose

Anyone can reach these routes. Each is in the report's list of open
routes, with why it is no finding. None of them is a mistake.

| File | Why it is no finding | Code |
|---|---|---|
| `blog/contact.py` | `contact` adds notes that only `inbox`, behind a login, reads, and mails the address `CONTACT_EMAIL` sets. It fills the editors' inbox | none |
| `blog/accounts.py` | `signup` makes an account, and nothing else, so its write is part of signing up | none |
| `blog/firstrun.py` | `setup` runs only while there is no user. It makes the first account and the first tag, as a first run's set-up does | none |
| `blog/purchases.py` | `show_receipt` finds a purchase by the key in its receipt's link, which the model makes at random for each purchase. Only someone sent the link can open it | none |
| `blog/views.py` | `post_list` sends every post to anyone. Other open pages send posts too, so posts are the blog's public pages and no private record | none |
| `blog/purchases.py` | `tag_name` sends a tag's name to anyone. `rename_tag`, behind a login, reads a tag but sends back only its id. Only `tag_counts` in `moderation.py`, for staff alone, sends tag names, and a page for staff shows public labels too, so tags are no private record | Listed: staff also sends |
| `blog/purchases.py` | `purchase_ids` lists the purchases' ids to anyone. Its read asks for the ids alone, and an id says nothing of what was bought or by whom | none |
