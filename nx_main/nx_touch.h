#pragma once

#include <switch.h>
#include "../common/common.h"

struct touchInfo_s {
    bool gestureInProgress;
    HidTouchState firstTouch;
    HidTouchState prevTouch;
    bool isTap;
    int initMenuXPos;
    int initMenuIndex;
    int lastSlideSpeed;
    /* hbmenu-grid: vertical drag scrolling of the grid */
    bool gridDrag;       /* this gesture started on the grid and scrolls it */
    int initGridTop;     /* menu->gridTop when the gesture started */
    int lastSlideSpeedY; /* finger y movement in the last frame (fling) */
};

void touchInit(void);
void handleTouch(menu_s* menu);