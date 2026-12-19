# TypeScript 写法

打开的文件是 `.ts`、`.tsx` 时用；没看到文件，不按“项目大概用 TypeScript”的猜测来读。先按[原则](principles.md)“类型纪律”和“守住边界”，这里是它们在 TypeScript 里的写法。项目另有约定的从项目。

| 规则 | 要点 |
|---|---|
| 可辨识联合 | 用一个字面量判别字段（如 `kind`）建模各种变体，让不可能的状态表示不出来。不用一袋可选字段 |
| 品牌类型 | 给原始类型打品牌 `& { readonly __brand: "X" }`，让它们混不了。在边界校验一次。品牌只能来自一个真去验证的类型守卫（`input is AgentId`），绝不来自 `as` |
| 构造式建模 | 把形状造成非法的值构造不出来：非空用 `[T, ...T[]]`，偶数长度用 `[T, T][]`，时间段用起点加时长。不靠运行时守卫，不指望细化类型 |
| 最简单的全函数类型 | 只要对它的每个操作都是全的，就保持 `T[]`。只在宽类型逼出 `!`、强转或“不可能发生”的抛错时，才加强成 `NonEmpty<T>` |
| `unknown` 而不是 `any` | 外部数据是 `unknown` |
| 先用 schema 再手写守卫 | 手写逐个属性的类型守卫之前，先用仓库已有的运行时 schema 库，从 schema 推出类型，比如 `z.infer` |
| 不用 `as` 强转 | 每个 `as` 都是一个等着发生的运行时崩溃。只在校验之后强转 |
| 收窄的优先级 | 判别字段 switch > `in` > `typeof`/`instanceof` > 自定义类型守卫 > `as` |
| 类型守卫 | 必须真的验证它声称的东西。撒谎的守卫比 `as` 更糟，因为 bug 藏在一个说“安全”的名字后面。命名用 `isX` 或 `hasX` |
| 穷尽检查 | 在 default 分支里写 `const _exhaustive: never = x;`，加了新变体编译器就报错 |
| `satisfies` 而不是 `as` | 校验值，又不把字面量类型放宽 |
| 边界校验 | 在数据进来的地方解析成一个有名字的领域类型。`Record<string, unknown>`（不管怎么拼写）停在这次解析为止。内部信任类型 |
| 从 schema 推类型 | 声明新接口之前，先用 `Pick`/`Omit`/`Parameters`/`ReturnType`/`Awaited`/`typeof` |
| 对象参数 | 传对象，不传位置参数，让参数顺序自己说明自己。热路径上跳过（每帧渲染、分词器、解析器） |
| 真测试 | 能跑的就不模拟。优先用框架真的测试原语并带泄漏和释放检查，界面在运行中的构建里验。只模拟本地跑不了的 |
| 结构化遥测 | 优先用结构化的日志诊断，带够从一个编号就能调试的上下文。发出去的代码里不留 `console.log` |

## 示例

下面每条对应上表一条规则。背后的原则和语言无关。

### 品牌类型

给原始类型打品牌，让它们混不了。在边界校验一次，下游代码信任这个类型。照 `readonly __brand: "X"` 这个形状写，不另造约定。

```ts
type AgentId = string & { readonly __brand: "AgentId" };
function isAgentId(input: string): input is AgentId { return isUUID(input); }
function parseAgentId(input: string): AgentId {
  if (!isAgentId(input)) throw new Error(`Invalid agent id: ${input}`);
  return input;
}
function focusAgent(id: AgentId): void { /* input is trusted */ }
```

### 可辨识联合

每个变体共用同一个字段名，各自的值唯一，这样不可能的组合表示不出来。选一个判别字段名（`kind`、`type`、`tag`），一直用它。

```ts
// 不要：布尔加可选字段，矛盾的状态能存在
type DiffState = { loading: boolean; diff?: GitDiff; error?: string };
// 要：只有合法状态存在
type DiffState =
  | { kind: "loading" }
  | { kind: "ready"; diff: GitDiff }
  | { kind: "error"; error: string };
```

### 构造式建模

用全是合法的部件把类型造出来，而不是给一个宽类型加运行时检查。

```ts
type NonEmpty<T> = [T, ...T[]];
// 不要：T[] 加一个每个调用方都得重复的长度检查
function pickWinner(entries: string[]): string {
  if (entries.length === 0) throw new Error("no entries");
  return entries[Math.floor(Math.random() * entries.length)];
}
// 要：这个类型的空值根本不存在
function pickWinner(entries: NonEmpty<string>): string {
  return entries[Math.floor(Math.random() * entries.length)];
}
// 进来的是普通 T[] 时，用守卫收窄一次，之后这个事实跟着类型走
const isNonEmpty = <T>(arr: T[]): arr is NonEmpty<T> => arr.length > 0;
// 偶数长度，用成对的形式
type Pairs<T> = [T, T][];
// 时间段：不要靠注释守不变量（start <= end）
type TimeRangeBad = { start: Date; end: Date };
// 要：负的时间段写不出来，需要终点时再算
type TimeRange = { start: Date; durationMs: number };
```

`durationMs` 保持普通数字。只有在一个裸数字可能被传到要时长的地方时，才按品牌类型给它打品牌，不要条件反射地打。选能让坏状态构造不出来的表示法，再在上面暴露你要的读法（`pairs.flat()`、一个 `rangeEnd()` 辅助函数）。

### 最简单的全函数类型

别什么都加强。对它的每个操作都是全的，就保持 `T[]`：

```ts
const sum = (xs: number[]) => xs.reduce((a, b) => a + b, 0); // [] 得 0，没问题
```

宽类型逼你在用的地方撒谎时才加强。迹象是 `!`、`arr[0] as T` 和“不可能发生”的抛错：

```ts
// 不要：把不完整偷偷塞过编译器
function newestSession(sessions: Session[]): Session { return sessions.at(0)!; }
// 要：加强输入，断言消失
function newestSession(sessions: NonEmpty<Session>): Session { return sessions[0]; }
```

把结果放宽成 `Session | undefined` 是另一种全函数的签名。

### `unknown` 而不是 `any`

外部数据永远是 `unknown`，用之前先收窄。外部来源包括 RPC 载荷、`JSON.parse`、`postMessage`、进程间通信、文件内容、环境变量、数据库结果。

```ts
// 不要
function handle(input: any) { return input.foo.bar; }
// 要
function handle(input: unknown) {
  if (typeof input === "object" && input !== null && "foo" in input) {
    // 已收窄；访问由编译器核对
  }
}
```

### 先用 schema 再手写守卫

给外部数据手写逐个属性的类型守卫之前，先找仓库的运行时 schema 库和已有的 schema。让一个 schema 负责校验，TypeScript 类型从它推出来。不要同时维护一个 schema、一个重复的接口和一个守卫，它们会互相漂开。

```ts
import { z } from "zod";
const UserSchema = z.object({ id: z.string().uuid(), role: z.enum(["admin", "member"]) });
type User = z.infer<typeof UserSchema>;
function parseUser(input: unknown): User { return UserSchema.parse(input); }
```

失败是预期之中的一条分支时用 `safeParse`。仓库用的是别的 schema 库时，用它对应的推导工具。不为一个守卫新加一个 schema 依赖：这条规则偏向的是代码库已经信任的那套 schema。

### 不用 `as` 强转

每个 `as` 都可能是一次运行时崩溃。只在类型系统核实了说法之后才强转。

```ts
// 不要
const user = data as User;
// 不要：撒谎的守卫
function isUser(data: unknown): data is User {
  return typeof data === "object" && data !== null && "id" in data;
}
// 要
const userSchema = z.object({ id: z.string(), name: z.string() });
type User = z.infer<typeof userSchema>;
function parseUser(data: unknown): User { return userSchema.parse(data); }
```

类型先有的时候，给校验器标注它要证明的类型，编译器就会拒绝一个证明得比类型少的校验器。把下面对象里的 `name` 去掉，赋值就编译不过：

```ts
type User = { id: string; name: string };
const userSchema: z.ZodType<User> = z.object({ id: z.string(), name: z.string() });
```

从现有代码里去掉一个 `as` 时，先找出 TypeScript 为什么推不出来：缺判别字段，就加一个、改成可辨识联合；源类型太宽（比如 `Record<string, unknown>`），就收窄它；边界没类型，就用负责这个形状的 schema 解析，只在没有 schema 的地方才加一个；确实表达不了，就用品牌类型或 `satisfies`。

### 收窄的优先级

从最好到最后的手段：可辨识联合的 switch 或 if（编译器自动收窄）；`in`（`"key" in obj` 收窄到含这个键的变体）；`typeof`、`instanceof`（原始类型和类实例）；自定义类型守卫（上面的都不够时）；`as`（只在校验之后）。

```ts
function area(s: Shape): number {
  if ("radius" in s) return Math.PI * s.radius ** 2; // 收窄到圆
  return s.width * s.height; // 收窄到矩形
}
```

### 类型守卫

守卫必须真的验证它声称的东西。能用判别字段收窄时优先用它。

```ts
function isCircle(s: Shape): s is Shape & { kind: "circle" } { return s.kind === "circle"; }
```

### 穷尽检查

在 default 分支里把判别对象赋给一个 `never` 类型的局部变量。有返回值的 switch 用返回的写法，语句式的 switch 用 `void` 的写法。

```ts
function area(s: Shape): number {
  switch (s.kind) {
    case "circle": return Math.PI * s.radius ** 2;
    case "rect": return s.width * s.height;
    default: { const _exhaustive: never = s; return _exhaustive; }
  }
}
function handle(s: Shape): void {
  switch (s.kind) {
    case "circle": drawCircle(s); break;
    case "rect": drawRect(s); break;
    default: { const _exhaustive: never = s; void _exhaustive; }
  }
}
```

### `satisfies` 而不是 `as`

```ts
// 不要：放宽了，丢了字面量类型
const config = { theme: "dark", cols: 3 } as Config;
// 要：既校验，又保留字面量类型；config.theme 是 "dark"，不是 string
const config = { theme: "dark", cols: 3 } satisfies Config;
```

### 边界校验

在数据进来的地方校验一次，内部信任类型。传输格式（proto、JSON-RPC）解析时忽略未知字段，这样向前兼容的改动不会弄坏旧客户端。持久化的 JSON 用带版本号的数据块，解析外面包一层 try/catch。不在调用链深处重复校验。

### 从 schema 推类型

`.proto`、OpenAPI 规范、GraphQL schema 或数据库迁移已经定义了一个形状时，从生成的类型推，不重复声明。

```ts
// 不要：重复的形状，schema 一改就漂
type CheckSummary = { totalCount: number; checks: { name: string; status: string }[] };
function renderChecks(s: CheckSummary) { /* ... */ }
// 要：从生成的 schema 类型推
import type { ChecksMessage } from "<生成的模块>";
function renderChecks(s: Pick<ChecksMessage, "totalCount" | "checks">) { /* ... */ }
```

### 对象参数

```ts
// 不要：两个参数换了位置照样编译
openFile(uri, { startLineNumber: 10, startColumn: 1, endLineNumber: 10, endColumn: 1 });
// 要：和顺序无关，自己说明自己
openFile({ uri, selection: { startLineNumber: 10, startColumn: 1, endLineNumber: 10, endColumn: 1 } });
```

热路径上跳过：每帧渲染、分词器、解析器，任何在紧循环里、分配开销要紧的地方。
