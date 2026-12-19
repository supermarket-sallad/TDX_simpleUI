


uniform int
	u_multiSample;

uniform vec4 
	u_linecolor,
	u_mixtocol;

const float radius = 16;
const float tension = 4;

float sdSquircleBox(vec2 p, vec2 b, float r, float n){
	vec2 q = abs(p) - b + r;
	vec2 c = max(q, 0.0);
	float cornerDist = pow(pow(c.x, n) + pow(c.y, n), 1.0 / n);
	return cornerDist + min(max(q.x, q.y), 0.0) - r;
}

uniform sampler2D 
	chopSamples;
	
out vec4 oFragColor;

vec4 over(vec4 fg, vec4 bg)
{
    float a = fg.a + bg.a * (1.0 - fg.a);
    vec3 rgb = (fg.rgb * fg.a + bg.rgb * bg.a * (1.0 - fg.a)) / max(a, 1e-4);
    return vec4(rgb, a);
}

void main()
{

	
	float px = TDPanelPixelSize();
	vec2 size = TDPanelSize();
	vec2 pos = TDPanelPos();
	

	
	vec2 halfsize = size / 2;
	float box = sdSquircleBox(pos - halfsize, halfsize, radius, tension);
	

	pos *= px;
	size *= px;
	
	vec2  uv = TDPanelUV();
	ivec2 inputSize = textureSize(chopSamples, 0);
	
	
	vec4 linecolor = vec4(0);
	vec4 lineCol = u_linecolor;
	if(u_multiSample >= 1){
		int id = int(floor(uv.x * inputSize.x));
		for(int i = 0; i < inputSize.y; ++i){
			float colt = float(i) / float(inputSize.y);
			float height = texelFetch(chopSamples, ivec2(id, i), 0).x;
			float trace = pos.y - size.y / 2.0 - height * size.y * 0.4;
			trace = (trace);	
			float lineWidth = px;
			float line = smoothstep(lineWidth * 2, 0, trace);
			vec4 newline = mix(u_linecolor, u_mixtocol, colt) * vec4(1,1,1,line);
			linecolor = over(linecolor, newline);	
		}
	} else{
		for(int i = 0; i < inputSize.y; ++i){
			int id = int(floor((1.0 - uv.y) * inputSize.y)); 
			float colt = float(id) / float(inputSize.y);
	//	float fid = fract(uv.y * float(inputSize.y));
			float val = texelFetch(chopSamples, ivec2(0, id), 0).x;

			float t = uv.x - (val );
		//	t *= max(-(abs(fid) - 0.5), t);
			
		//	t = val < 0? step( 0, t ) * step(uv.x, 0.5) : step( t,0 ) * step( 0.5, uv.x);
		t = step(t,0);
			linecolor = vec4(1,1,1,t) * mix(u_mixtocol, u_linecolor, colt);
		}
	}

	vec4 color = vec4(linecolor);
	color *= clamp(-box, 0, 1);

	oFragColor = TDOutputSwizzle(color);
}

