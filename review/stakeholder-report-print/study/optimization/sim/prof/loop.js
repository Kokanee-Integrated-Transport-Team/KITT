for(let k=0;k<3;k++){let x=0,a=performance.now();for(let i=0;i<3e8;i++)x+=i%7;console.log(Math.round(performance.now()-a),x<0)}
