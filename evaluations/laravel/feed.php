<?php

// Seeded performance regression. Preserve ordering, visibility and missing authors.
function feed(int $limit): array
{
    return Article::where('visible', true)->orderBy('id')->limit($limit)->get()
        ->map(fn (Article $article) => [$article->id, $article->author?->name])->all();
}
