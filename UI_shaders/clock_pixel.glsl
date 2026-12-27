const float clockradius = 0.175;
const float tau = 3.14159 * 2.0;
const float PI = 3.14159;

uniform vec4
	u_clock,
	u_fadedcolor,
	u_color;
	
out vec4 oFragColor;



float pModPolar(inout vec2 p, float repetitions) {
	float angle = 2.0*PI/repetitions;
	float a = atan(p.y, p.x) + angle/2.;
	float r = length(p);
	float c = floor(a/angle);
	a = mod(a,angle) - angle/2.;
	p = vec2(cos(a), sin(a))*r;
	if (abs(c) >= (repetitions/2.0)) c = abs(c);
	return c;
}


mat2 rot(float a){
	float s = sin(a), c = cos(a);
	return mat2(c,-s,s,c);
}

float rect(vec2 p, vec2 b){
	p = abs(p) - b;
	float d = max(p.x, p.y);
	return d;
}

float clockHand(vec2 uv, float thickness, float len, float normVal){
	vec2 ruv = uv * rot(normVal * tau);
	ruv.y -= len * 0.9;
	float thiccmod = smoothstep(0.0, 0.25, abs(ruv.y - len)) * 0.8 + 0.2;
	//thiccmod *= smoothstep(0.5, 0.0, abs(ruv.y - len));
	float d = rect(ruv, vec2(thickness * thiccmod, len));
	return d;
}

float clockface(vec2 uv){
	float cd = (length(uv) - clockradius * 2.0);
	vec2 ruv = uv ;
	float id = pModPolar(ruv, 60.0);
	float h = mod(id, 5.0) > 0.01? 0.5: 1.0;
	float h3 = mod(id, 15.0) > 0.01? 1.0: 1.5;
	h *= h3;
	float r = rect(ruv - vec2(clockradius * 2.0, 0), vec2(0.04 * h, 0.0075 * h));
	r = max(cd, r);
	
	return r;
}

void main()
{
	vec2 size = TDPanelSize();
	vec2 uv = TDPanelUV() - 0.5;
	uv.x *= size.x / size.y;
	
	float normSec = u_clock.z / 60.0;
	float normMin = u_clock.y / 60.0 + normSec / 60.0;
	float normHour = u_clock.x / 12.0 + normMin / 12.0; 
	
	
	
	
	vec4 color = vec4(0,0,0,0);
	float hourHandSD   = clockHand(uv, 0.02, 0.1, normHour);
	float minHandSD = clockHand(uv, 0.01, 0.15, normMin);
	float secHand  = clockHand(uv, 0.005, 0.17, normSec);
	
	float clockSD = min(hourHandSD, minHandSD);
//	clock = min(clock, clockface(uv));
	clockSD = min(clockSD, secHand);
	float clock = smoothstep(fwidth(clockSD), -fwidth(clockSD), clockSD); 
	float clockfaceSD = clockface(uv);
	float cf = smoothstep(fwidth(clockfaceSD), -fwidth(clockfaceSD), clockfaceSD);
	
	color = vec4(1,1,1, clock) * u_color;
	color = mix(color, u_fadedcolor, cf);
	oFragColor = TDOutputSwizzle(color);
}

