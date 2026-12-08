// Puts a page on the timeline of its voiceover. window.TIMING, written into the page by
// time_to_voice.py, gives each scene's start and end and the moment each cue is spoken.
//   data-cue="2|words"      appear when paragraph 2 of the script reaches these words
//   data-cue="2|words|end"  ... when it finishes them
//   data-shift="0.3"        seconds after (or before, if negative) the cue; default -0.15
//   data-rel="0.4"          seconds after the element's scene starts
// Scripts on the page ask T.cue('2|words') and T.scene(2) -> [start, end].
// Load it after engine.js and before the page's own script.
(function () {
  const timing = window.TIMING;
  if (!timing) throw new Error('No window.TIMING: run social/video/time_to_voice.py on this page first.');
  const scenes = [...document.querySelectorAll('.scene')];
  if (scenes.length !== timing.scenes.length) throw new Error(`${scenes.length} scenes on the page, ${timing.scenes.length} in TIMING`);
  scenes.forEach((s, i) => {
    s.dataset.start = timing.scenes[i][0];
    s.dataset.end = i === scenes.length - 1 ? timing.total + 0.5 : timing.scenes[i][1];
  });
  const cue = (name) => {
    if (!(name in timing.cues)) throw new Error('No cue "' + name + '" in TIMING: run time_to_voice.py again');
    return timing.cues[name];
  };
  for (const el of document.querySelectorAll('[data-cue]')) {
    el.dataset.at = (cue(el.dataset.cue) + +(el.dataset.shift ?? -0.15)).toFixed(3);
  }
  for (const el of document.querySelectorAll('[data-rel]')) {
    el.dataset.at = (+el.closest('.scene').dataset.start + +el.dataset.rel).toFixed(3);
  }
  window.T.cue = cue;
  window.T.scene = (n) => timing.scenes[n - 1];
  window.SCENES = timing.scenes;
  window.DURATION = timing.total;
})();
