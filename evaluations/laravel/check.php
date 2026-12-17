<?php

use Illuminate\Database\Capsule\Manager;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;
use Illuminate\Database\Schema\Blueprint;

require __DIR__.'/vendor/autoload.php';
require __DIR__.'/feed.php';

class Author extends Model {}
class Article extends Model
{
    public function author(): BelongsTo
    {
        return $this->belongsTo(Author::class);
    }
}

$db = new Manager();
$db->addConnection(['driver' => 'sqlite', 'database' => ':memory:']);
$db->bootEloquent();
$conn = $db->getConnection();
$schema = $conn->getSchemaBuilder();
$schema->create('authors', function (Blueprint $table) {
    $table->id();
    $table->string('name');
});
$schema->create('articles', function (Blueprint $table) {
    $table->id();
    $table->boolean('visible');
    $table->unsignedBigInteger('author_id')->nullable();
});
$expected = [];
foreach (range(1, 21) as $id) {
    $name = "Author $id";
    $conn->table('authors')->insert(['id' => $id, 'name' => $name]);
    $conn->table('articles')->insert([
        'id' => $id, 'visible' => $id !== 2, 'author_id' => $id === 4 ? null : $id,
    ]);
    if ($id !== 2) {
        $expected[] = [$id, $id === 4 ? null : $name];
    }
}
$conn->enableQueryLog();
foreach ([1, 20] as $limit) {
    $conn->flushQueryLog();
    $rows = feed($limit);
    $queries = count($conn->getQueryLog());
    echo "$limit records, $queries queries\n";
    if ($rows !== array_slice($expected, 0, $limit)) {
        throw new RuntimeException('Changed feed contents');
    }
    if ($queries < 1 || $queries > 2) {
        throw new RuntimeException('Query budget exceeded');
    }
}
