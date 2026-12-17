# Relationship loading

For a feed displaying each author's name, accessing $post->author inside a loop can issue a query per post. Keep the existing visibility scope and include both matching keys.

```php
$posts = $visiblePosts->select(['id', 'title', 'author_id'])
    ->with('author:id,name')
    ->withCount('comments')
    ->orderBy('id')->paginate(25);
```

This example assumes standard keys and an existing scoped builder. Check custom keys, missing authors, soft deletes and comment visibility. Use the loaded comments_count attribute instead of calling comments()->count() per row. If the view needs the actual comments, counts alone are insufficient.
