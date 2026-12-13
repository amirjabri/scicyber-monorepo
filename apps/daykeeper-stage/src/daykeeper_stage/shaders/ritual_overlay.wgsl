// Pass 3: additive HDR spores, horizon ring, seat orbs, Trickster and weakest cut.
struct U {
    u0: vec4<f32>, u1: vec4<f32>, u2: vec4<f32>, u3: vec4<f32>,
    u4: vec4<f32>, u5: vec4<f32>, u6: vec4<f32>,
};

@group(0) @binding(0) var<uniform> u: U;
@group(0) @binding(1) var<storage, read> seats: array<vec4<f32>>;
@group(0) @binding(2) var<storage, read> score_steps: array<vec4<f32>>;
@group(0) @binding(3) var<storage, read> spores: array<vec4<f32>>;

struct VOut {
    @builtin(position) pos: vec4<f32>,
    @location(0) color: vec3<f32>,
};

fn palette(id: f32) -> vec3<f32> {
    if (id < 0.5) { return vec3<f32>(0.88, 0.44, 0.29); }
    if (id < 1.5) { return vec3<f32>(0.33, 0.84, 0.83); }
    return vec3<f32>(0.86, 0.65, 0.26);
}

@vertex
fn spore_vs(
    @builtin(vertex_index) vertex: u32,
    @builtin(instance_index) instance: u32,
) -> VOut {
    let sp = spores[instance];
    let seat = instance % 7u;
    let palette_id = seats[seat].y;
    let stretch = 1.0 + 2.0 * clamp(length(sp.zw) * 40.0, 0.0, 1.0);
    var offsets = array<vec2<f32>, 6>(
        vec2<f32>(-1.0, -1.0), vec2<f32>(1.0, -1.0), vec2<f32>(-1.0, 1.0),
        vec2<f32>(-1.0, 1.0), vec2<f32>(1.0, -1.0), vec2<f32>(1.0, 1.0)
    );
    let aspect = u.u0.z / max(1.0, u.u0.w);
    let center = vec2<f32>(sp.x * 2.0 - 1.0, sp.y * 2.0 - 1.0) * vec2<f32>(aspect, 1.0);
    let size = 0.004 + 0.002 * sp.w;
    let offset = offsets[vertex] * vec2<f32>(size, size * stretch);
    var out: VOut;
    out.pos = vec4<f32>(center + offset, 0.0, 1.0);
    out.color = palette(palette_id) * (0.5 + 0.5 * sp.w);
    return out;
}

@fragment
fn spore_fs(in: VOut) -> @location(0) vec4<f32> {
    let glow = in.color * 0.6 * (1.0 + u.u4.w);
    return vec4<f32>(glow, 1.0);
}

@vertex
fn full_vs(@builtin(vertex_index) index: u32) -> @builtin(position) vec4<f32> {
    var corners = array<vec2<f32>, 3>(
        vec2<f32>(-1.0, -1.0), vec2<f32>(3.0, -1.0), vec2<f32>(-1.0, 3.0)
    );
    return vec4<f32>(corners[index], 0.0, 1.0);
}

fn orb(uv: vec2<f32>, center: vec2<f32>, radius: f32) -> f32 {
    return 1.0 - smoothstep(radius * 0.4, radius, distance(uv, center));
}

fn segment(uv: vec2<f32>, a: vec2<f32>, b: vec2<f32>) -> f32 {
    let pa = uv - a;
    let ba = b - a;
    let h = clamp(dot(pa, ba) / max(1e-5, dot(ba, ba)), 0.0, 1.0);
    return distance(pa, ba * h);
}

@fragment
fn full_fs(@builtin(position) frag: vec4<f32>) -> @location(0) vec4<f32> {
    let uv = vec2<f32>(frag.x / u.u0.z, frag.y / u.u0.w) * 2.0 - 1.0;
    let aspect = u.u0.z / max(1.0, u.u0.w);
    let p = uv * vec2<f32>(aspect, 1.0);
    var color = vec3<f32>(0.0);
    let ring = abs(length(p) - 0.78);
    color = color + vec3<f32>(0.16, 0.22, 0.3) * (1.0 - smoothstep(0.0, 0.01, ring));
    for (var seat = 0; seat < 7; seat = seat + 1) {
        let angle = -1.5707963 + f32(seat) * 0.8976 + u.u0.x * 0.02;
        let center = vec2<f32>(cos(angle), sin(angle)) * 0.78;
        let palette_id = seats[seat].y;
        let connected = seats[seat].x;
        color = color + palette(palette_id) * orb(p, center, 0.035) * (0.25 + 0.5 * connected);
    }
    let trickster = vec2<f32>(cos(0.5), sin(0.5)) * 0.78;
    let diamond = abs(p.x - trickster.x) + abs(p.y - trickster.y);
    color = color + vec3<f32>(0.66, 0.46, 1.0) * (1.0 - smoothstep(0.0, 0.05, diamond)) * (0.4 + u.u6.x);
    let left = vec2<f32>(seats[7].x, seats[7].y);
    let right = vec2<f32>(seats[7].x, seats[7].y);
    let arc = segment(p, left * 0.0 + vec2<f32>(-0.4, 0.0), right * 0.0 + vec2<f32>(0.4, 0.0));
    color = color + vec3<f32>(0.8, 0.55, 0.2) * (1.0 - smoothstep(0.0, 0.02, arc)) * seats[7].z;
    return vec4<f32>(color, 1.0);
}
