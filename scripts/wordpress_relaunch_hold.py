"""Apply the approved relaunch hold to exact WordPress posts."""

import json
import os
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener

POSTS_URL = "https://public-api.wordpress.com/wp/v2/sites/109675820/posts"
MANIFESTO_ID = 4279
MANIFESTO_SLUG = "cybernetic-mutualism-provisional-manifesto"
SCHEDULED = {
    4318: ("industrial-policy-that-can-learn-from-failure", "2026-12-08T11:00:00"),
    4321: ("can-europe-replace-the-infrastructure-it-uses-up", "2026-12-09T11:00:00"),
}
PUBLISHED = {
    4281: "after-dark-mutualism",
    4284: "antinomies-are-dynamical-systems",
    4285: "marx-against-the-philosophy-of-misery",
    4286: "the-base-has-a-topology",
    4287: "uber-financialization-and-premature-deindustrialization",
    4291: "temporal-sovereignty",
    4293: "what-would-a-revolution-look-like-now",
    4296: "the-real-limits-of-public-spending",
    4301: "what-would-trigger-a-fiscal-adjustment-in-brazil",
    4323: "what-progress-leaves-behind",
    4315: "the-symmetrical-macroeconomic-constitution-for-brazil",
}
POST_FIELDS = (
    "id", "slug", "status", "date", "date_gmt", "title", "content", "excerpt",
    "categories", "tags", "comment_status", "ping_status", "featured_media",
)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def request(path, *, token=None, status=None):
    headers = {"Accept": "application/json", "Cache-Control": "no-cache"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = None
    if status:
        headers["Content-Type"] = "application/json"
        data = json.dumps({"status": status}).encode()
    try:
        with build_opener(NoRedirect()).open(
            Request(POSTS_URL + path, data=data, headers=headers), timeout=15
        ) as response:
            return json.load(response), response.headers
    except HTTPError as error:
        raise RuntimeError(f"WordPress returned HTTP {error.code} for {path}") from None


def get_post(post_id, token):
    fields = ",".join(POST_FIELDS)
    return request(f"/{post_id}?context=edit&_fields={fields}", token=token)[0]


def check_post(post, post_id, slug, statuses):
    if (post["id"], post["slug"]) != (post_id, slug) or post["status"] not in statuses:
        raise RuntimeError(f"Post {post_id} did not match the approved identity and status")


def public_ids():
    query = urlencode({
        "after": "2026-08-29T00:00:00",
        "per_page": 100,
        "_fields": "id",
    })
    posts, headers = request(f"?{query}")
    if int(headers["X-WP-Total"]) != len(posts):
        raise RuntimeError("The public archive lookup returned an incomplete list")
    return {post["id"] for post in posts}


def main():
    token = os.environ.get("WORDPRESS_ACCESS_TOKEN")
    if not token:
        raise RuntimeError("The configured WordPress token is unavailable")
    manifesto = get_post(MANIFESTO_ID, token)
    check_post(manifesto, MANIFESTO_ID, MANIFESTO_SLUG, {"publish"})

    targets = [
        (post_id, slug, "future", "draft", scheduled_for)
        for post_id, (slug, scheduled_for) in SCHEDULED.items()
    ] + [
        (post_id, slug, "publish", "private", None)
        for post_id, slug in PUBLISHED.items()
    ]
    snapshots = {}
    expected_public = {MANIFESTO_ID}
    for post_id, slug, before, after, scheduled_for in targets:
        post = get_post(post_id, token)
        check_post(post, post_id, slug, {before, after})
        if scheduled_for and post["status"] == "future" and post["date_gmt"] != scheduled_for:
            raise RuntimeError(f"Post {post_id} does not match the approved schedule")
        if post["status"] == "publish":
            expected_public.add(post_id)
        snapshots[post_id] = post

    if public_ids() != expected_public:
        raise RuntimeError("The public archive differs from the approved list")
    print("Preflight passed for eleven archived essays and two scheduled essays", flush=True)

    differences = []
    for post_id, slug, before, after, scheduled_for in targets:
        snapshot = snapshots[post_id]
        if snapshot["status"] != after:
            request(f"/{post_id}?_fields=id,status", token=token, status=after)
        post = get_post(post_id, token)
        check_post(post, post_id, slug, {after})
        changed = []
        for field in POST_FIELDS:
            if field == "status":
                continue
            if field in {"title", "content", "excerpt"}:
                same = snapshot[field]["raw"] == post[field]["raw"]
            else:
                same = snapshot[field] == post[field]
            if not same:
                changed.append(field)
        if changed:
            differences.append(f"{post_id}: {', '.join(changed)}")
        print(f"Verified {post_id}: {after}", flush=True)

    check_post(get_post(MANIFESTO_ID, token), MANIFESTO_ID, MANIFESTO_SLUG, {"publish"})
    print("Verified the original manifesto is still published", flush=True)
    if differences:
        raise RuntimeError("WordPress changed additional fields: " + "; ".join(differences))


if __name__ == "__main__":
    main()
