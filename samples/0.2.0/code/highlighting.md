# Highlighted code

Compare these examples in a light and a dark preview theme. The examples are
rendered as text; opening this document does not run them.

## TypeScript

```ts
interface Task {
  title: string;
  done: boolean;
}

const tasks: Task[] = [{ title: "Review the draft", done: false }];
const open = tasks.filter((task) => !task.done);
```

## Python

```python
def total_hours(estimates):
    """Add the estimates without rounding each item."""
    return sum(estimates)

hours = total_hours([2, 1, 0.5])
```

## JSON

```json
{
  "title": "A small project update",
  "ready": true,
  "estimates": [2, 1]
}
```

## Shell

```sh
# An example command, displayed rather than executed.
printf '%s\n' 'Ready for review'
```

## JavaScript

The `js` alias selects the JavaScript grammar.

```js
export function summarize(tasks) {
  const done = tasks.filter((task) => task.done).length;
  return `${done} of ${tasks.length} done`;
}
```

## HTML

```html
<section class="summary">
  <h2>Project update</h2>
  <p>Two of three tasks are <strong>done</strong>.</p>
</section>
```

## CSS

```css
.summary {
  border-left: 4px solid #1f5f4a;
  padding: 0.5rem 1rem;
}
```

## SQL

```sql
SELECT title, estimate_hours
FROM tasks
WHERE done = FALSE
ORDER BY estimate_hours DESC;
```

## Rust

```rust
fn total_hours(estimates: &[f64]) -> f64 {
    estimates.iter().sum()
}
```

## Go

```go
package main

import "fmt"

func main() {
	fmt.Println("Ready for review")
}
```

## Java

```java
public record Task(String title, boolean done) {
    public Task complete() {
        return new Task(title, true);
    }
}
```

## C#

The `cs` alias selects the C# grammar.

```cs
var open = tasks.Where(task => !task.Done).Select(task => task.Title).ToList();
Console.WriteLine($"{open.Count} tasks open");
```

## C++

```cpp
#include <vector>

double total(const std::vector<double>& estimates) {
    double sum = 0;
    for (double hours : estimates) sum += hours;
    return sum;
}
```

## Ruby

```ruby
class Task
  attr_reader :title

  def initialize(title)
    @title = title
  end
end
```

## Diff

```diff
 Reviewer: Dana
-Draft ready: no
+Draft ready: yes
```

## Dockerfile

The `dockerfile` alias selects the Docker grammar.

```dockerfile
FROM node:26-alpine
WORKDIR /app
COPY . .
CMD ["node", "server.js"]
```

## TOML

```toml
[project]
title = "A small project update"
ready = true
```

## PowerShell

```powershell
Get-ChildItem -Path ./notes -Filter *.md | Measure-Object
```

## Plain text

```
An unlabeled fence stays plain.
It does not need a language grammar.
```

A `text` label says the same on purpose: no grammar and no diagnostic.

```text
Labelled as plain text.
```

## Other fence forms

A tilde fence accepts the `yml` alias for YAML:

~~~yml
title: Review
ready: true
~~~

Four backticks can quote a Markdown example containing a three-backtick fence:

````markdown
```bash
printf '%s\n' 'Ready'
```
````

Try `markfolio.preview.codeTheme: editor` to follow editor syntax colours,
`default` for the preview's theme pair, or a fixed theme such as `github-dark`,
`dracula` or `tokyo-night`. Change it on the Workspace tab of a copy, as
[the theme exercise](../markdown/themes-and-css.md) describes, and restore it
with **Reset Setting** from the setting's gear; Undo does not reverse a setting.
